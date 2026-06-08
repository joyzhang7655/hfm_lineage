# -*- coding: utf-8 -*-
"""
初始化HFM血缘数据
从Excel中提取的血缘关系
"""

# ODS层数据源
ODS_DATASETS = [
    # FTP上传
    {"key": "ftp_gea_bs", "name": "FTP_STAT_GEA_BS", "database": "ftp_landing", "schema": "hfm_stat", "layer": "ODS", "description": "GEA法报FTP上传-BS", "owner": "丁晓明"},
    {"key": "ftp_fpa_bs", "name": "FTP_STAT_FPA_BS", "database": "ftp_landing", "schema": "hfm_stat", "layer": "ODS", "description": "FPA法报FTP上传-BS", "owner": "丁晓明"},
    {"key": "ftp_candy_bs", "name": "FTP_STAT_CANDY_BS", "database": "ftp_landing", "schema": "hfm_stat", "layer": "ODS", "description": "CANDY法报FTP上传-BS", "owner": "丁晓明"},
    {"key": "ftp_gea_pl", "name": "FTP_STAT_GEA_PL", "database": "ftp_landing", "schema": "hfm_stat", "layer": "ODS", "description": "GEA法报FTP上传-PL", "owner": "丁晓明"},
    {"key": "ftp_fpa_pl", "name": "FTP_STAT_FPA_PL", "database": "ftp_landing", "schema": "hfm_stat", "layer": "ODS", "description": "FPA法报FTP上传-PL", "owner": "丁晓明"},
    {"key": "ftp_candy_pl", "name": "FTP_STAT_CANDY_PL", "database": "ftp_landing", "schema": "hfm_stat", "layer": "ODS", "description": "CANDY法报FTP上传-PL", "owner": "丁晓明"},
    {"key": "ftp_gea_mgmt", "name": "FTP_MGMT_GEA", "database": "ftp_landing", "schema": "hfm_mgmt", "layer": "ODS", "description": "GEA管报FTP上传", "owner": "丁晓明"},
    {"key": "ftp_fpa_mgmt", "name": "FTP_MGMT_FPA", "database": "ftp_landing", "schema": "hfm_mgmt", "layer": "ODS", "description": "FPA管报FTP上传", "owner": "丁晓明"},
    {"key": "ftp_candy_mgmt", "name": "FTP_MGMT_CANDY", "database": "ftp_landing", "schema": "hfm_mgmt", "layer": "ODS", "description": "CANDY管报FTP上传", "owner": "丁晓明"},
    # 补录平台
    {"key": "supplement_stat", "name": "补录平台_法报", "database": "EDW", "schema": "SUPPLEMENT", "layer": "ODS", "description": "补录平台法报数据", "owner": "丁晓明"},
    {"key": "supplement_mgmt", "name": "补录平台_管报", "database": "EDW", "schema": "SUPPLEMENT", "layer": "ODS", "description": "补录平台管报数据", "owner": "丁晓明"},
    # SAP
    {"key": "sap_bs", "name": "FAGLFLEXT", "database": "SAP", "schema": "FINANCE", "layer": "ODS", "description": "SAP科目余额表", "owner": "丁晓明"},
    {"key": "sap_bseg", "name": "ZFI_EUHFM_BSEG_ENTER", "database": "SAP", "schema": "FINANCE", "layer": "ODS", "description": "SAP凭证明细表", "owner": "丁晓明"},
    # 库龄
    {"key": "inv_mm001", "name": "ztab_mm001_10", "database": "SAP", "schema": "MM", "layer": "ODS", "description": "SAP库龄数据", "owner": "丁晓明"},
    {"key": "inv_plant", "name": "ztab_plant_aging", "database": "SAP", "schema": "MM", "layer": "ODS", "description": "SAP工厂库龄", "owner": "丁晓明"},
    {"key": "inv_ccr", "name": "ZRMM001_10_CCR", "database": "SAP", "schema": "MM", "layer": "ODS", "description": "SAP CCR库龄", "owner": "丁晓明"},
    # 账龄
    {"key": "aging_ap", "name": "zpbc_int_ap_euahfm", "database": "SAP", "schema": "FI", "layer": "ODS", "description": "SAP应付账龄", "owner": "丁晓明"},
    {"key": "aging_ar", "name": "zpbc_int_ar_euahfm", "database": "SAP", "schema": "FI", "layer": "ODS", "description": "SAP应收账龄", "owner": "丁晓明"},
    {"key": "aging_gl", "name": "zpbc_int_gl_euahfm", "database": "SAP", "schema": "FI", "layer": "ODS", "description": "SAP总账账龄", "owner": "丁晓明"},
    # 资产
    {"key": "asset", "name": "zpbc_asset_euhfm", "database": "SAP", "schema": "FI", "layer": "ODS", "description": "SAP资产变动", "owner": "丁晓明"},
]

# DWD层数据集
DWD_DATASETS = [
    {"key": "dwd_ftp_supplement_stat", "name": "FTP_补录平台_法报_Total", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "FTP+补录平台汇总（法报）", "owner": "丁晓明"},
    {"key": "dwd_ftp_supplement_mgmt", "name": "FTP_补录平台_管报_Total", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "FTP+补录平台汇总（管报）", "owner": "丁晓明"},
    {"key": "dwd_upload_stat", "name": "DWD_GLOBALHFM_UPLOAD_STAT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "补录与FTP汇总明细（法报）", "owner": "丁晓明"},
    {"key": "dwd_upload_mgmt", "name": "DWD_GLOBALHFM_UPLOAD_MGMT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "补录与FTP汇总明细（管报）", "owner": "丁晓明"},
    {"key": "dwd_trial_balance", "name": "dwd_EUHFM_Trial_balance", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "科目余额表（不含补录）", "owner": "丁晓明"},
    {"key": "dwd_ghfm_tb", "name": "DWFMA_GHFM_TB", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "科目余额表（维度匹配）", "owner": "董安雷"},
    {"key": "dwd_document", "name": "dwi_EUHFM_Document", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "凭证明细表", "owner": "丁晓明"},
    {"key": "dwd_doc_fct", "name": "DW.DWFMA_GHFM_DOC_FCT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "凭证明细及补录损益汇总", "owner": "张玉丽"},
    {"key": "dwd_sa", "name": "DW.DWFMA_SA_D_FCT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "收入明细处理", "owner": "董安雷"},
    {"key": "dwd_ct", "name": "DW.DWFMA_CT_D_FCT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "成本明细处理", "owner": "张玉丽"},
    {"key": "dwd_fe", "name": "DW.DWFMA_FE_D_FCT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "费用明细处理", "owner": "董安雷"},
    {"key": "dwd_ot", "name": "DW.DWFMA_OT_D_FCT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "其他损益明细处理", "owner": "张玉丽"},
    {"key": "dwd_pl_tot", "name": "DW.DWFMA_PL_TOT_FCT_V", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "损益明细汇总视图", "owner": "张玉丽"},
    {"key": "dwd_330a", "name": "DW.DWFMA_GHFM_RP330A_D_FCT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "330内部往来发生", "owner": "张玉丽"},
    {"key": "dwd_330_tot", "name": "DW.DWSFMA_GHFM_RP330_TOT_FCT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "330内部往来汇总", "owner": "张玉丽"},
    {"key": "dwd_inv", "name": "DW.DWD_EUHFM_INVENTORY", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "库存明细处理", "owner": "丁晓明"},
    {"key": "dwd_inv_fct", "name": "DW.DWDFMA_GHFM_INV_FCT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "库存明细（含补录）", "owner": "丁晓明"},
    {"key": "dwd_aging_fct", "name": "DW.DWDFMA_GHFM_AGING_FCT", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "账龄明细处理", "owner": "丁晓明"},
    {"key": "dwd_asset", "name": "dwd_EUHFM_Asset", "database": "hfm_dw", "schema": "dwd", "layer": "DWD", "description": "资产变动明细", "owner": "丁晓明"},
]

# DWS层数据集
DWS_DATASETS = [
    {"key": "dws_tb", "name": "DW.DWFMA_GHFM_TB_S_FCT", "database": "hfm_dw", "schema": "dws", "layer": "DWS", "description": "科目余额表（HFM维度汇总）", "owner": "张玉丽"},
    {"key": "dws_330_tot", "name": "DW.DWFMA_GHFM_RP330_TOT_S_FCT", "database": "hfm_dw", "schema": "dws", "layer": "DWS", "description": "330内部往来汇总", "owner": "张玉丽"},
    {"key": "dws_inv", "name": "DWFMA_INVENTORY_S_FCT", "database": "hfm_dw", "schema": "dws", "layer": "DWS", "description": "库存汇总", "owner": "张玉丽/刘昊"},
    {"key": "dws_aging_tot", "name": "DWS_EUHFM_AGING_TOTAL", "database": "hfm_dw", "schema": "dws", "layer": "DWS", "description": "账龄汇总", "owner": "丁晓明"},
    {"key": "dws_asset", "name": "DWS_EUHFM_Asset", "database": "hfm_dw", "schema": "dws", "layer": "DWS", "description": "资产变动汇总", "owner": "丁晓明"},
]

# ADS层数据集
ADS_DATASETS = [
    {"key": "ads_tb_stat", "name": "DW.ADSFMA_GHFM_TB_STAT_FCT", "database": "hfm_dw", "schema": "ads", "layer": "ADS", "description": "科目余额表（法报）", "owner": "PwC邵超"},
    {"key": "ads_tb_mgmt", "name": "DW.ADSFMA_GHFM_TB_MGMT_FCT", "database": "hfm_dw", "schema": "ads", "layer": "ADS", "description": "科目余额表（管报）", "owner": "PwC邵超"},
    {"key": "ads_330_stat", "name": "DW.ADSFMA_GHFM_RP330_STAT_FCT", "database": "hfm_dw", "schema": "ads", "layer": "ADS", "description": "330内部往来（法报）", "owner": "PwC邵超"},
    {"key": "ads_330_mgmt", "name": "DW.ADSFMA_GHFM_RP330_MGMT_FCT", "database": "hfm_dw", "schema": "ads", "layer": "ADS", "description": "330内部往来（管报）", "owner": "PwC邵超"},
    {"key": "ads_inv_stat", "name": "ADS_INV_STAT", "database": "hfm_dw", "schema": "ads", "layer": "ADS", "description": "库存（法报）", "owner": "PwC邵超"},
    {"key": "ads_inv_mgmt", "name": "ADS_INV_MGMT", "database": "hfm_dw", "schema": "ads", "layer": "ADS", "description": "库存（管报）", "owner": "PwC邵超"},
    {"key": "ads_aging_stat", "name": "ADS_AGING_SUM_STAT", "database": "hfm_dw", "schema": "ads", "layer": "ADS", "description": "账龄（法报）", "owner": "PwC邵超"},
    {"key": "ads_aging_mgmt", "name": "ADS_AGING_SUM_MGMT", "database": "hfm_dw", "schema": "ads", "layer": "ADS", "description": "账龄（管报）", "owner": "PwC邵超"},
    {"key": "ads_asset_stat", "name": "ADS_ASSET_STAT", "database": "hfm_dw", "schema": "ads", "layer": "ADS", "description": "资产变动（法报）", "owner": "PwC邵超"},
    {"key": "ads_asset_mgmt", "name": "ADS_ASSET_MGMT", "database": "hfm_dw", "schema": "ads", "layer": "ADS", "description": "资产变动（管报）", "owner": "PwC邵超"},
]

# ITF层数据集
ITF_DATASETS = [
    {"key": "itf_upload_stat", "name": "ITF_GLOBALHFM_UPLOAD_STAT", "database": "hfm_dw", "schema": "itf", "layer": "ITF", "description": "补录平台实时接口（法报）", "owner": "PwC邵超"},
    {"key": "itf_upload_mgmt", "name": "ITF_GLOBALHFM_UPLOAD_MGMT", "database": "hfm_dw", "schema": "itf", "layer": "ITF", "description": "补录平台实时接口（管报）", "owner": "PwC邵超"},
]

# 血缘关系定义
LINEAGE = [
    # FTP -> 汇总
    ("ftp_gea_bs", "dwd_ftp_supplement_stat"),
    ("ftp_fpa_bs", "dwd_ftp_supplement_stat"),
    ("ftp_candy_bs", "dwd_ftp_supplement_stat"),
    ("ftp_gea_pl", "dwd_ftp_supplement_stat"),
    ("ftp_fpa_pl", "dwd_ftp_supplement_stat"),
    ("ftp_candy_pl", "dwd_ftp_supplement_stat"),
    ("supplement_stat", "dwd_ftp_supplement_stat"),
    ("dwd_ftp_supplement_stat", "dwd_upload_stat"),

    ("ftp_gea_mgmt", "dwd_ftp_supplement_mgmt"),
    ("ftp_fpa_mgmt", "dwd_ftp_supplement_mgmt"),
    ("ftp_candy_mgmt", "dwd_ftp_supplement_mgmt"),
    ("supplement_mgmt", "dwd_ftp_supplement_mgmt"),
    ("dwd_ftp_supplement_mgmt", "dwd_upload_mgmt"),

    # SAP BS -> 科目余额
    ("sap_bs", "dwd_trial_balance"),
    ("dwd_trial_balance", "dwd_ghfm_tb"),
    ("dwd_upload_stat", "dwd_ghfm_tb"),
    ("dwd_upload_mgmt", "dwd_ghfm_tb"),

    # SAP BSEG -> 凭证明细
    ("sap_bseg", "dwd_document"),
    ("dwd_document", "dwd_doc_fct"),
    ("dwd_upload_stat", "dwd_doc_fct"),
    ("dwd_upload_mgmt", "dwd_doc_fct"),

    # P&L处理
    ("dwd_doc_fct", "dwd_sa"),
    ("dwd_doc_fct", "dwd_ct"),
    ("dwd_doc_fct", "dwd_fe"),
    ("dwd_doc_fct", "dwd_ot"),
    ("dwd_sa", "dwd_pl_tot"),
    ("dwd_ct", "dwd_pl_tot"),
    ("dwd_fe", "dwd_pl_tot"),
    ("dwd_ot", "dwd_pl_tot"),

    # 330往来
    ("dwd_ct", "dwd_330a"),
    ("dwd_330a", "dwd_330_tot"),
    ("dwd_upload_stat", "dwd_330_tot"),
    ("dwd_upload_mgmt", "dwd_330_tot"),

    # 库存
    ("inv_mm001", "dwd_inv"),
    ("inv_plant", "dwd_inv"),
    ("inv_ccr", "dwd_inv"),
    ("dwd_inv", "dwd_inv_fct"),
    ("dwd_upload_stat", "dwd_inv_fct"),
    ("dwd_upload_mgmt", "dwd_inv_fct"),

    # 账龄
    ("aging_ap", "dwd_aging_fct"),
    ("aging_ar", "dwd_aging_fct"),
    ("aging_gl", "dwd_aging_fct"),
    ("dwd_upload_stat", "dwd_aging_fct"),
    ("dwd_upload_mgmt", "dwd_aging_fct"),

    # 资产
    ("asset", "dwd_asset"),

    # DWD -> DWS
    ("dwd_ghfm_tb", "dws_tb"),
    ("dwd_330_tot", "dws_330_tot"),
    ("dwd_inv_fct", "dws_inv"),
    ("dwd_aging_fct", "dws_aging_tot"),
    ("dwd_asset", "dws_asset"),

    # DWS -> ADS
    ("dws_tb", "ads_tb_stat"),
    ("dws_tb", "ads_tb_mgmt"),
    ("dws_330_tot", "ads_330_stat"),
    ("dws_330_tot", "ads_330_mgmt"),
    ("dws_inv", "ads_inv_stat"),
    ("dws_inv", "ads_inv_mgmt"),
    ("dws_aging_tot", "ads_aging_stat"),
    ("dws_aging_tot", "ads_aging_mgmt"),
    ("dws_asset", "ads_asset_stat"),
    ("dws_asset", "ads_asset_mgmt"),

    # DWD -> ITF
    ("dwd_upload_stat", "itf_upload_stat"),
    ("dwd_upload_mgmt", "itf_upload_mgmt"),
]


def init_all_data():
    """初始化所有数据到数据库"""
    import sqlite3

    db_path = "hfm_lineage.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # 创建表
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

    # 清空现有数据
    cursor.execute("DELETE FROM lineage")
    cursor.execute("DELETE FROM datasets")

    # 插入所有数据集
    all_datasets = ODS_DATASETS + DWD_DATASETS + DWS_DATASETS + ADS_DATASETS + ITF_DATASETS

    for ds in all_datasets:
        cursor.execute("""
            INSERT INTO datasets (key, name, database, schema, layer, description, owner)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (ds['key'], ds['name'], ds['database'], ds['schema'],
              ds['layer'], ds['description'], ds['owner']))

    # 插入血缘关系
    for source, target in LINEAGE:
        cursor.execute("""
            INSERT INTO lineage (source_key, target_key)
            VALUES (?, ?)
        """, (source, target))

    conn.commit()
    conn.close()

    print(f"✅ 已初始化 {len(all_datasets)} 个数据集")
    print(f"✅ 已初始化 {len(LINEAGE)} 条血缘关系")


if __name__ == "__main__":
    init_all_data()
    print("\n💡 运行 'streamlit run hfm_lineage_app.py' 启动Web界面")