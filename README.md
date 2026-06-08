# HFM数据传输血缘关系管理工具

轻量级血缘管理工具，无需Docker/MySQL，基于Python + SQLite + Streamlit。

## 快速开始

### 1. 安装依赖

```powershell
cd E:\Users\25072140\Desktop\AI任务\superset报表分析\hfm_lineage
pip install -r requirements.txt
```

### 2. 初始化数据

```powershell
python init_data.py
```

### 3. 启动Web界面

```powershell
streamlit run hfm_lineage_app.py
```

然后在浏览器打开 http://localhost:8501

## 功能

- **查看血缘图** - 可视化展示ODS→DWD→DWS→ADS→ITF完整数据流转
- **查询表** - 查看某个表的上游数据来源和下游数据去向
- **管理数据** - 手动添加数据集和血缘关系
- **导入Excel** - 从Excel文件导入新的血缘定义
- **导出Mermaid** - 下载Mermaid格式的流程图，可用于Draw.io或mermaid.live

## 数据层说明

| 层级 | 说明 |
|------|------|
| ODS | 数据源层 (SAP、FTP、补录平台) |
| DWD | 明细层 (数据清洗、转换) |
| DWS | 汇总层 (HFM维度汇总) |
| ADS | 应用层 (法报/管报最终输出) |
| ITF | 接口层 (实时数据接口) |

## 文件说明

- `hfm_lineage_app.py` - Streamlit Web应用
- `init_data.py` - 数据初始化脚本
- `hfm_lineage.db` - SQLite数据库文件（运行后自动生成）
- `requirements.txt` - Python依赖