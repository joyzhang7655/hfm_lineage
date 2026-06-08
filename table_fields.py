# -*- coding: utf-8 -*-
"""
HFM血缘数据 - 表字段定义
从Excel中提取的表字段信息
"""

# 表字段定义
TABLE_FIELDS = {
    # ODS层
    "FTP_STAT_GEA_BS": {
        "description": "GEA法报FTP上传-资产负债表",
        "layer": "ODS",
        "fields": [
            {"name": "ACCOUNT", "type": "VARCHAR", "description": "科目编码"},
            {"name": "ENTITY", "type": "VARCHAR", "description": "实体"},
            {"name": "PERIOD", "type": "VARCHAR", "description": "期间"},
            {"name": "BALANCE", "type": "DECIMAL", "description": "余额"},
            {"name": "CURRENCY", "type": "VARCHAR", "description": "币种"},
        ]
    },
    "FAGLFLEXT": {
        "description": "SAP科目余额表",
        "layer": "ODS",
        "fields": [
            {"name": "RACCT", "type": "VARCHAR", "description": "科目"},
            {"name": "RPOST", "type": "VARCHAR", "description": "过账期间"},
            {"name": "TSLVT", "type": "DECIMAL", "description": "总账金额"},
            {"name": "RWCUR", "type": "VARCHAR", "description": "本位币"},
            {"name": "PRCTR", "type": "VARCHAR", "description": "利润中心"},
            {"name": "KOSTL", "type": "VARCHAR", "description": "成本中心"},
        ]
    },
    "ZFI_EUHFM_BSEG": {
        "description": "SAP凭证明细表",
        "layer": "ODS",
        "fields": [
            {"name": "BUKRS", "type": "VARCHAR", "description": "公司代码"},
            {"name": "BELNR", "type": "VARCHAR", "description": "会计凭证号"},
            {"name": "GJAHR", "type": "VARCHAR", "description": "财年"},
            {"name": "BUDAT", "type": "DATE", "description": "过账日期"},
            {"name": "WAERS", "type": "VARCHAR", "description": "凭证币种"},
            {"name": "WRBTR", "type": "DECIMAL", "description": "凭证金额"},
            {"name": "HKONT", "type": "VARCHAR", "description": "总账科目"},
            {"name": "PRCTR", "type": "VARCHAR", "description": "利润中心"},
        ]
    },
    "ztab_mm001_10": {
        "description": "SAP库龄数据",
        "layer": "ODS",
        "fields": [
            {"name": "MATNR", "type": "VARCHAR", "description": "物料编码"},
            {"name": "WERKS", "type": "VARCHAR", "description": "工厂"},
            {"name": "LGORT", "type": "VARCHAR", "description": "库存地点"},
            {"name": "CLABS", "type": "DECIMAL", "description": "库存数量"},
            {"name": "STATS", "type": "VARCHAR", "description": "库龄状态"},
        ]
    },
    "zpbc_int_ap_euahfm": {
        "description": "SAP应付账龄",
        "layer": "ODS",
        "fields": [
            {"name": "LIFNR", "type": "VARCHAR", "description": "供应商编码"},
            {"name": "BUKRS", "type": "VARCHAR", "description": "公司代码"},
            {"name": "WAERS", "type": "VARCHAR", "description": "币种"},
            {"name": "DMBTR", "type": "DECIMAL", "description": "本位币金额"},
            {"name": "ZBD1T", "type": "INT", "description": "付款期限1"},
        ]
    },
    "zpbc_asset_euhfm": {
        "description": "SAP资产变动",
        "layer": "ODS",
        "fields": [
            {"name": "ANLN1", "type": "VARCHAR", "description": "资产编号"},
            {"name": "BUKRS", "type": "VARCHAR", "description": "公司代码"},
            {"name": "AFABE", "type": "VARCHAR", "description": "资产类别"},
            {"name": "NAFAG", "type": "DECIMAL", "description": "当期变动"},
            {"name": "TJAHR", "type": "VARCHAR", "description": "年度"},
        ]
    },

    # DWD层
    "DWD_GLOBALHFM_UPLOAD_STAT": {
        "description": "补录与FTP汇总明细（法报）",
        "layer": "DWD",
        "fields": [
            {"name": "ACCOUNT", "type": "VARCHAR", "description": "HFM科目"},
            {"name": "ENTITY", "type": "VARCHAR", "description": "HFM实体"},
            {"name": "ICP", "type": "VARCHAR", "description": "关联方"},
            {"name": "DATA_ORG", "type": "VARCHAR", "description": "数据来源(FTP/补录)"},
            {"name": "PERIOD", "type": "VARCHAR", "description": "期间"},
            {"name": "AMOUNT", "type": "DECIMAL", "description": "金额"},
        ]
    },
    "DWFMA_GHFM_TB": {
        "description": "科目余额表（完成HFM维度匹配）",
        "layer": "DWD",
        "fields": [
            {"name": "ACCOUNT", "type": "VARCHAR", "description": "HFM科目"},
            {"name": "ENTITY", "type": "VARCHAR", "description": "HFM实体"},
            {"name": "ICP", "type": "VARCHAR", "description": "关联方"},
            {"name": "CURRENCY", "type": "VARCHAR", "description": "币种"},
            {"name": "PERIOD", "type": "VARCHAR", "description": "期间"},
            {"name": "YTD_BALANCE", "type": "DECIMAL", "description": "YTD余额"},
            {"name": "BS_PL_FLAG", "type": "VARCHAR", "description": "BS/PL标识"},
        ]
    },
    "DWFMA_GHFM_DOC_FCT": {
        "description": "凭证明细及补录损益汇总",
        "layer": "DWD",
        "fields": [
            {"name": "DOC_NO", "type": "VARCHAR", "description": "凭证号"},
            {"name": "DOC_DATE", "type": "DATE", "description": "凭证日期"},
            {"name": "ACCOUNT", "type": "VARCHAR", "description": "科目"},
            {"name": "ENTITY", "type": "VARCHAR", "description": "实体"},
            {"name": "ICP", "type": "VARCHAR", "description": "关联方"},
            {"name": "PRCTR", "type": "VARCHAR", "description": "利润中心"},
            {"name": "AMOUNT", "type": "DECIMAL", "description": "金额"},
            {"name": "SOURCE", "type": "VARCHAR", "description": "来源(SAP/补录)"},
        ]
    },
    "DWFMA_SA_D_FCT": {
        "description": "收入明细处理",
        "layer": "DWD",
        "fields": [
            {"name": "DOC_NO", "type": "VARCHAR", "description": "凭证号"},
            {"name": "ENTITY", "type": "VARCHAR", "description": "HFM实体"},
            {"name": "ICP", "type": "VARCHAR", "description": "关联方"},
            {"name": "PRODUCT", "type": "VARCHAR", "description": "产品"},
            {"name": "REVENUE", "type": "DECIMAL", "description": "收入金额"},
            {"name": "YTD_REVENUE", "type": "DECIMAL", "description": "YTD收入"},
        ]
    },
    "DWFMA_CT_D_FCT": {
        "description": "成本明细处理",
        "layer": "DWD",
        "fields": [
            {"name": "DOC_NO", "type": "VARCHAR", "description": "凭证号"},
            {"name": "ENTITY", "type": "VARCHAR", "description": "HFM实体"},
            {"name": "ICP", "type": "VARCHAR", "description": "关联方"},
            {"name": "COST_TYPE", "type": "VARCHAR", "description": "成本类型"},
            {"name": "COST_AMOUNT", "type": "DECIMAL", "description": "成本金额"},
            {"name": "YTD_COST", "type": "DECIMAL", "description": "YTD成本"},
        ]
    },
    "DWFMA_GHFM_RP330A_D_FCT": {
        "description": "330内部往来发生",
        "layer": "DWD",
        "fields": [
            {"name": "DOC_NO", "type": "VARCHAR", "description": "凭证号"},
            {"name": "ENTITY_FROM", "type": "VARCHAR", "description": "转出实体"},
            {"name": "ENTITY_TO", "type": "VARCHAR", "description": "转入实体"},
            {"name": "ICP_ENTITY", "type": "VARCHAR", "description": "ICP实体"},
            {"name": "AMOUNT", "type": "DECIMAL", "description": "发生金额"},
            {"name": "YTD_AMOUNT", "type": "DECIMAL", "description": "YTD金额"},
        ]
    },

    # DWS层
    "DWFMA_GHFM_TB_S_FCT": {
        "description": "科目余额表（HFM维度汇总）",
        "layer": "DWS",
        "fields": [
            {"name": "ACCOUNT", "type": "VARCHAR", "description": "HFM科目"},
            {"name": "ENTITY", "type": "VARCHAR", "description": "HFM实体"},
            {"name": "ICP", "type": "VARCHAR", "description": "关联方"},
            {"name": "CURRENCY", "type": "VARCHAR", "description": "币种"},
            {"name": "PERIOD", "type": "VARCHAR", "description": "期间"},
            {"name": "YTD_BALANCE", "type": "DECIMAL", "description": "YTD余额"},
        ]
    },
    "DWFMA_GHFM_RP330_TOT_S_FCT": {
        "description": "330内部往来发生（HFM维度汇总）",
        "layer": "DWS",
        "fields": [
            {"name": "ENTITY_FROM", "type": "VARCHAR", "description": "转出实体"},
            {"name": "ENTITY_TO", "type": "VARCHAR", "description": "转入实体"},
            {"name": "ICP", "type": "VARCHAR", "description": "关联方"},
            {"name": "YTD_AMOUNT", "type": "DECIMAL", "description": "YTD金额"},
        ]
    },

    # ADS层
    "ADSFMA_GHFM_TB_STAT_FCT": {
        "description": "科目余额表（法报）",
        "layer": "ADS",
        "fields": [
            {"name": "ACCOUNT", "type": "VARCHAR", "description": "HFM科目"},
            {"name": "ENTITY", "type": "VARCHAR", "description": "HFM实体"},
            {"name": "ICP", "type": "VARCHAR", "description": "关联方"},
            {"name": "PERIOD", "type": "VARCHAR", "description": "期间"},
            {"name": "YTD_BALANCE", "type": "DECIMAL", "description": "YTD余额"},
            {"name": "MTD_BALANCE", "type": "DECIMAL", "description": "当月余额"},
        ]
    },
    "ADSFMA_GHFM_TB_MGMT_FCT": {
        "description": "科目余额表（管报）",
        "layer": "ADS",
        "fields": [
            {"name": "ACCOUNT", "type": "VARCHAR", "description": "HFM科目"},
            {"name": "ENTITY", "type": "VARCHAR", "description": "HFM实体"},
            {"name": "ICP", "type": "VARCHAR", "description": "关联方"},
            {"name": "PERIOD", "type": "VARCHAR", "description": "期间"},
            {"name": "YTD_BALANCE", "type": "DECIMAL", "description": "YTD余额"},
            {"name": "MTD_BALANCE", "type": "DECIMAL", "description": "当月余额"},
        ]
    },

    # ITF层
    "ITF_GLOBALHFM_UPLOAD_STAT": {
        "description": "补录平台实时接口（法报）",
        "layer": "ITF",
        "fields": [
            {"name": "ACCOUNT", "type": "VARCHAR", "description": "HFM科目"},
            {"name": "ENTITY", "type": "VARCHAR", "description": "HFM实体"},
            {"name": "ICP", "type": "VARCHAR", "description": "关联方"},
            {"name": "AMOUNT", "type": "DECIMAL", "description": "金额"},
            {"name": "UPDATE_TIME", "type": "TIMESTAMP", "description": "更新时间"},
        ]
    },
}


def get_table_fields(table_name: str) -> dict:
    """获取表字段信息"""
    return TABLE_FIELDS.get(table_name, {"description": "未知", "layer": "N/A", "fields": []})


def get_all_table_names() -> list:
    """获取所有表名"""
    return list(TABLE_FIELDS.keys())


def init_fields_to_db():
    """初始化字段信息到数据库"""
    import sqlite3

    db_path = "hfm_lineage.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # 创建字段表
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

    # 清空现有字段数据
    cursor.execute("DELETE FROM table_fields")

    # 插入字段数据
    for table_name, table_info in TABLE_FIELDS.items():
        for field in table_info.get("fields", []):
            cursor.execute("""
                INSERT OR REPLACE INTO table_fields
                (table_name, field_name, field_type, field_description)
                VALUES (?, ?, ?, ?)
            """, (table_name, field["name"], field.get("type", ""), field.get("description", "")))

    conn.commit()
    conn.close()

    print(f"已初始化 {len(TABLE_FIELDS)} 个表的字段信息")


if __name__ == "__main__":
    init_fields_to_db()
    print("\n可用表:", list(TABLE_FIELDS.keys()))