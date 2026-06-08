"""
HFM数据传输血缘关系管理工具
轻量级版本 - 无需Docker/MySQL
"""

import streamlit as st
import pandas as pd
import sqlite3
import os

DB_PATH = "hfm_lineage.db"

# ============ 数据库初始化 ============
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS datasets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            database TEXT,
            schema TEXT,
            layer TEXT,
            platform TEXT,
            description TEXT,
            owner TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lineage (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_key TEXT NOT NULL,
            target_key TEXT NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS table_fields (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            table_name TEXT NOT NULL,
            field_name TEXT NOT NULL,
            field_type TEXT,
            field_description TEXT,
            UNIQUE(table_name, field_name)
        )
    """)

    conn.commit()
    conn.close()

# ============ 数据操作 ============
def get_all_datasets():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM datasets ORDER BY layer, name", conn)
    conn.close()
    return df

def get_lineage(target_key):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("""
        SELECT l.*, s.name as source_name, s.layer as source_layer, s.description as source_desc
        FROM lineage l
        JOIN datasets s ON l.source_key = s.key
        WHERE l.target_key = ?
    """, conn, params=(target_key,))
    conn.close()
    return df

def get_downstream(source_key):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("""
        SELECT l.*, t.name as target_name, t.layer as target_layer, t.description as target_desc
        FROM lineage l
        JOIN datasets t ON l.target_key = t.key
        WHERE l.source_key = ?
    """, conn, params=(source_key,))
    conn.close()
    return df

def get_table_fields(table_name):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("""
        SELECT field_name, field_type, field_description
        FROM table_fields
        WHERE table_name = ?
        ORDER BY field_name
    """, conn, params=(table_name,))
    conn.close()
    return df

def search_tables(keyword):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("""
        SELECT * FROM datasets
        WHERE name LIKE ? OR description LIKE ? OR key LIKE ?
        ORDER BY layer, name
    """, conn, params=(f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))
    conn.close()
    return df

# ============ Mermaid图生成 ============
def generate_mermaid():
    conn = sqlite3.connect(DB_PATH)
    datasets_df = pd.read_sql("SELECT * FROM datasets", conn)
    lineage_df = pd.read_sql("SELECT * FROM lineage", conn)
    conn.close()

    if datasets_df.empty:
        return "flowchart TD; MSG[\"请先添加数据\"]"

    lines = ["flowchart TB"]

    # 按层分组
    layers = {}
    for _, row in datasets_df.iterrows():
        layer = row.get('layer', 'OTHER')
        if layer not in layers:
            layers[layer] = []
        layers[layer].append(row)

    # subgraph
    for layer, tables in layers.items():
        layer_name = {"ODS": "数据源", "DWD": "明细层", "DWS": "汇总层", "ADS": "应用层", "ITF": "接口层"}.get(layer, layer)
        lines.append(f'    subgraph {layer}["{layer}-{layer_name}"]')
        for row in tables:
            name = row['name'][:25] if pd.notna(row['name']) else row['key']
            lines.append(f'        {row["key"]}["{name}"]')
        lines.append("    end")

    # 血缘边
    if not lineage_df.empty:
        lines.append("")
        for _, row in lineage_df.iterrows():
            lines.append(f'    {row["source_key"]} --> {row["target_key"]}')

    return "\n".join(lines)

# ============ Streamlit 界面 ============
def main():
    st.set_page_config(page_title="HFM血缘管理", layout="wide")
    st.title("HFM数据传输血缘关系管理")

    init_db()

    # 侧边栏
    st.sidebar.title("导航")
    page = st.sidebar.radio("功能", [
        "查看血缘图",
        "查询表",
        "表字段信息",
        "搜索表",
        "管理数据"
    ])

    if page == "查看血缘图":
        st.header("血缘关系图")

        mermaid_code = generate_mermaid()
        with st.expander("Mermaid源码"):
            st.code(mermaid_code, language="markdown")

        st.info("💡 复制上方代码到 https://mermaid.live 查看可视化图")

        # 统计
        st.subheader("数据集统计")
        df = get_all_datasets()
        if not df.empty:
            cols = st.columns(5)
            layers = df['layer'].value_counts()
            for i, (layer, count) in enumerate(layers.items()):
                cols[i].metric(layer, count)

    elif page == "查询表":
        st.header("查询表的上游和下游")

        df = get_all_datasets()
        if df.empty:
            st.warning("暂无数据")
        else:
            tables = df['key'].tolist()
            selected = st.selectbox("选择表", tables)

            if selected:
                col1, col2 = st.columns(2)

                with col1:
                    st.subheader("上游 (数据来源)")
                    upstream = get_lineage(selected)
                    if not upstream.empty:
                        for _, row in upstream.iterrows():
                            with st.expander(f"{row['source_name']} ({row['source_layer']})"):
                                st.write(f"**描述**: {row['source_desc']}")
                    else:
                        st.info("无上游数据（可能是数据源表）")

                with col2:
                    st.subheader("下游 (数据去向)")
                    downstream = get_downstream(selected)
                    if not downstream.empty:
                        for _, row in downstream.iterrows():
                            with st.expander(f"{row['target_name']} ({row['target_layer']})"):
                                st.write(f"**描述**: {row['target_desc']}")
                    else:
                        st.info("无下游数据（可能是最终输出表）")

    elif page == "表字段信息":
        st.header("表字段信息")

        # 获取所有有字段信息的表
        conn = sqlite3.connect(DB_PATH)
        tables_with_fields = pd.read_sql("SELECT DISTINCT table_name FROM table_fields ORDER BY table_name", conn)
        conn.close()

        if tables_with_fields.empty:
            st.warning("暂无字段信息")
        else:
            table_names = tables_with_fields['table_name'].tolist()
            selected_table = st.selectbox("选择表", table_names)

            if selected_table:
                fields_df = get_table_fields(selected_table)

                if not fields_df.empty:
                    st.subheader(f"{selected_table} 字段列表")

                    # 显示字段表格
                    st.dataframe(
                        fields_df.rename(columns={
                            'field_name': '字段名',
                            'field_type': '类型',
                            'field_description': '说明'
                        }),
                        use_container_width=True
                    )

                    # 字段数量统计
                    st.info(f"共 {len(fields_df)} 个字段")
                else:
                    st.info("该表暂无字段信息")

    elif page == "搜索表":
        st.header("搜索表")

        keyword = st.text_input("搜索关键词", placeholder="输入表名或描述")

        if keyword:
            results = search_tables(keyword)
            if not results.empty:
                st.write(f"找到 {len(results)} 个结果:")
                for _, row in results.iterrows():
                    with st.expander(f"{row['name']} ({row['layer']})"):
                        st.write(f"**Key**: {row['key']}")
                        st.write(f"**描述**: {row['description']}")
                        st.write(f"**负责人**: {row['owner']}")
                        st.write(f"**库/Schema**: {row['database']}.{row['schema']}")

                        # 查看字段
                        fields = get_table_fields(row['name'])
                        if not fields.empty:
                            st.write("**字段**:")
                            st.dataframe(fields.rename(columns={
                                'field_name': '字段名',
                                'field_type': '类型',
                                'field_description': '说明'
                            }), use_container_width=True)
            else:
                st.info("未找到匹配的表")

    elif page == "管理数据":
        st.header("手动管理数据")

        tab1, tab2 = st.tabs(["添加数据集", "添加血缘关系"])

        with tab1:
            with st.form("add_dataset"):
                col1, col2 = st.columns(2)
                with col1:
                    key = st.text_input("表标识 (key)", placeholder="如: dwd_upload_stat")
                    name = st.text_input("表名称", placeholder="如: DWD_GLOBALHFM_UPLOAD_STAT")
                    layer = st.selectbox("数据层", ["ODS", "DWD", "DWS", "ADS", "ITF"])
                with col2:
                    database = st.text_input("数据库", placeholder="如: hfm_dw")
                    schema = st.text_input("Schema", placeholder="如: dwd")
                    owner = st.text_input("负责人")

                description = st.text_area("描述")

                if st.form_submit_button("添加"):
                    conn = sqlite3.connect(DB_PATH)
                    conn.execute("""
                        INSERT OR REPLACE INTO datasets (key, name, database, schema, layer, description, owner)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    """, (key, name, database, schema, layer, description, owner))
                    conn.commit()
                    conn.close()
                    st.success(f"已添加: {name}")

        with tab2:
            df = get_all_datasets()
            if not df.empty:
                tables = df['key'].tolist()
                with st.form("add_lineage"):
                    source = st.selectbox("上游表", tables, key="source")
                    target = st.selectbox("下游表", tables, key="target")
                    if st.form_submit_button("添加血缘"):
                        conn = sqlite3.connect(DB_PATH)
                        conn.execute("INSERT INTO lineage (source_key, target_key) VALUES (?, ?)", (source, target))
                        conn.commit()
                        conn.close()
                        st.success(f"已添加: {source} -> {target}")
            else:
                st.warning("请先添加数据集")

if __name__ == "__main__":
    main()