# Supply Chain Analytics — Microsoft Fabric

An end-to-end supply chain analytics project built entirely in Microsoft Fabric, covering data engineering, machine learning, dimensional modeling, and business intelligence reporting on a manufacturing/inventory dataset.

## Introduction

This project was built as a hands-on portfolio piece to learn the Microsoft Fabric platform end to end — from raw data ingestion through to a polished Power BI report. It simulates a real-world supply chain scenario: predicting stockouts, analyzing supplier lead times, and surfacing reorder decisions across a multi-warehouse, multi-region operation.

The dataset is a Kaggle manufacturing/inventory dataset containing daily-grain records across:
- **50 SKUs**
- **5 warehouses**
- **10 suppliers**
- **4 demand regions**
- **91,250 rows**, with columns spanning units sold, inventory level, supplier lead time, reorder point, order quantity, cost/price, promotion flag, and demand forecast

## Architecture

The project follows the Fabric roadmap end to end:

```
Data Factory → Data Engineering (Lakehouse + Notebooks) → Data Science (ML) → Data Warehouse → Power BI → Data Activator
```

**Workspace:** `Manufacturing`

| Layer | Fabric Item | Purpose |
|---|---|---|
| Ingestion / Lakehouse | `Supply_Chain_Dataset` (Lakehouse) | Raw data landing zone |
| Data Engineering | `nb_supply_chain_cleaning` (Notebook) | Spark-based cleaning & enrichment → `Supply_Chain_Cleaned` table (adds `Stock_Status`, `Year`, `Month`, `DayOfWeek`) |
| Data Science | `nb_stockout_prediction` (Notebook + ML Experiment) | Logistic Regression model predicting `Stock_Status` |
| Data Warehouse | `whsupply` (Warehouse) | Star schema for reporting |
| Semantic Layer | `sm_supply_chain` (Semantic Model) | Direct Lake model over the Warehouse |
| Reporting | `Supply_chain_powerbi` (Report) | Multi-page Power BI report |

### Star Schema (Warehouse)

- `Dim_SKU`, `Dim_Warehouse`, `Dim_Supplier`, `Dim_Region`, `Dim_Date`
- `Dim_SKU_Warehouse` — bridge table (surrogate key `SKU_Warehouse_ID`, 250 rows)
- `Fact_Inventory` — 91,250 rows, joined via the bridge table's surrogate key

Region and Warehouse are modeled as independent dimensions — each of the 5 warehouses serves all 4 demand regions, so Region represents market demand geography rather than warehouse location.

## Machine Learning

A Logistic Regression model was trained to predict `Stock_Status` (Healthy vs. Below Reorder Point):
- **Test accuracy:** ~94.47%
- Fabric auto-logged the run as an MLflow experiment ("Machine learning experiment")
- Class distribution is imbalanced: 86,209 Healthy vs. 5,041 Below Reorder Point — a factor to account for when interpreting accuracy

## Power BI Report

| Page | Content | Status |
|---|---|---|
| 1. Executive Summary | High-level KPIs across the supply chain | ✅ Built |
| 2. Reorder Decisions | Reorder Count by SKU (Top 10), Avg Lead Time by Supplier, Stockout Count by Supplier, action table | ✅ Built |
| 3. Stockout & Supplier Analysis | Stock Rate %, Stockout Count, Max Lead Time cards; Avg Lead Time vs. Stockout Count scatter by SKU | ✅ Built |
| 4. Demand & Forecast Accuracy | Forecast vs. actual demand analysis | 🔜 Planned |
| 5. Excess Inventory / Overstock Risk | Overstock risk analysis | 🔜 Planned |

**Key insight:** Supplier lead time does not strongly correlate with stockout frequency — e.g. SKU_1 has a short lead time but a high stockout count, suggesting demand volatility or reorder point tuning is a bigger driver of stockouts than supplier delay.

## Git Integration

This workspace is connected to Azure DevOps for source control (Organization: `VishwaPlanet`, Project: `Fabric Project`, branch: `main`). All Fabric items — Lakehouse, Warehouse, Notebooks, ML Experiment, Semantic Model, and Report — are version-controlled here.

> **Known limitation:** Warehouse items in Fabric currently have some Git integration quirks (a `Git_InvalidPath` error was encountered and resolved by committing the Warehouse item separately from the rest of the workspace). This is a known, actively-worked-on limitation in Fabric's Warehouse Git support.

## Tools Used

- Microsoft Fabric (free trial capacity)
- Power BI Desktop / Power BI Service
- PySpark (Fabric Notebooks)
- Azure DevOps (Git repository & version control)

## Roadmap / Next Steps

- [ ] Build Report Page 4 — Demand & Forecast Accuracy
- [ ] Build Report Page 5 — Excess Inventory / Overstock Risk
- [ ] Explore Data Activator for automated reorder alerts