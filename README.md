
# 🌫️ Mumbai Air Quality Analysis Dashboard

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458.svg)](https://pandas.pydata.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B.svg)](https://streamlit.io/)

An interactive data analysis and visualization dashboard to analyze Mumbai's air pollution trends from 2015 onwards. This project transforms 29,000+ rows of raw CSV data into actionable insights using Python's data science stack.

---

## 📌 Table of Contents
- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [Data Pipeline & Architecture](#-data-pipeline--architecture)
- [Installation](#-installation)
- [Usage](#-usage)
- [Key Insights](#-key-insights)
- [Screenshots](#-screenshots)
- [Future Scope](#-future-scope)

---

## 🎯 Project Overview

This project performs an end-to-end analysis of Mumbai's air quality data. The raw dataset contains 29,531 records across multiple Indian cities. Using Pandas, I filtered, cleaned, and aggregated the data to focus specifically on Mumbai. The processed insights are presented through a multi-chart Streamlit dashboard with interactive filtering.

**Problem Solved:** Raw air quality data is complex and hard to interpret. This dashboard converts it into visual stories with trends, distributions, and health impact metrics that stakeholders can understand instantly.

---

## ✨ Key Features

| Feature | Description | Technology Used |
| --- | --- | --- |
| **Interactive Date Filters** | Dropdown menus on main page to select custom date ranges | `Streamlit`, `Pandas` |
| **KPI Summary Cards** | Auto-calculated metrics: Avg AQI, Best/Worst Month, Unhealthy Days % | `Numpy`, `Pandas` |
| **Multi-Chart Analysis** | 4 visualization types in tabbed layout for comprehensive analysis | `Streamlit`, `Matplotlib` |
| **Trend Analysis** | Line chart comparing AQI vs PM2.5 over time to identify patterns | `st.line_chart()` |
| **Category Distribution** | Pie chart with legend showing % of Good, Poor, Severe days | `matplotlib.pyplot.pie()` |
| **Value Frequency** | Histogram showing most common AQI ranges and distribution | `matplotlib.pyplot.hist()` |
| **Data Export** | Download filtered data as CSV for further analysis | `pandas.to_csv()` |
| **Story-Driven Insights** | Conditional text that explains if air quality improved or worsened | `Python` conditional logic |

---

## 🛠️ Tech Stack

**Core Libraries:**
- **Python 3.8+** - Base programming language for data science workflow
- **Pandas** - Data manipulation: `read_csv()`, `groupby()`, `agg()`, `to_datetime()`, `value_counts()`, `isin()`, `loc[]`, `idxmax()`
- **Numpy** - Statistical operations: `mean()`, `max()`, `min()`, `sum()` for KPI calculations
- **Matplotlib** - Advanced visualizations: Pie chart with external legend, Histogram with custom bins
- **Streamlit** - Web dashboard framework: `selectbox()`, `metric()`, `tabs()`, `columns()`, `download_button()`
- **OpenPyXL** - Excel file I/O for intermediate processed data storage

**Why this stack?** Pandas + Numpy are industry standard for data analysis. Matplotlib provides publication-quality charts. Streamlit converts Python scripts to interactive web apps without requiring HTML/CSS/JS knowledge.

---

## 🔄 Data Pipeline & Architecture

This pipeline demonstrates end-to-end data engineering: ingestion, cleaning, transformation, aggregation, and visualization.

### **System Architecture - Text Flow**

 RAW DATA SOURCE
    city.csv (29,531 rows × 16 columns)
    ↓ pd.read_csv()[1]

 DATA PROCESSING - analysis.py
    - Filter: City equals Mumbai
    - Clean: Remove null AQI → 29,531 to 2,009 to 775 rows
    - Transform: to_datetime, to_period
    - Aggregate: groupby('Month').agg()
      - avg_aqi: mean()
      - days_count: count()
      - unhealthy_days: lambda with isin().sum()
    - Output: 775 daily records to ∼60 monthly records
    ↓ ExcelWriter()[2]

 PROCESSED DATA STORE
    mumbai_analysis_output.xlsx
    - Sheet 1: Monthly_Data (for line chart & histogram)
    - Sheet 2: Bucket_Data (for pie chart)
    ↓ pd.read_excel() with @st.cache_data[3]

 INTERACTIVE DASHBOARD - dashboard.py
    - INPUT: st.selectbox() date filters
    - LOGIC: Pandas boolean indexing
    - COMPUTE: np.mean(), np.sum(), idxmax()
    - OUTPUT: st.metric(), st.line_chart(), ax.pie(), ax.hist(), st.dataframe()
    ↓[4]

 END USER
    Browser: http://localhost:8501

### **Data Transformation Summary**

| Stage | Process | Input Rows | Output Rows | Key Function |
| --- | --- | --- | --- | --- |
| **Ingest** | Load CSV | - | 29,531 | `pd.read_csv()` |
| **Filter** | Mumbai only | 29,531 | 2,009 | `df[df['City'] == 'Mumbai']` |
| **Clean** | Remove null AQI | 2,009 | 775 | `df['AQI'].notna()` |
| **Aggregate** | Monthly groupby | 775 | ~60 | `groupby('Month').agg()` |
| **Export** | Save to Excel | ~60 | ~60 | `to_excel()` |
| **Visualize** | User filters | ~60 | Dynamic | `st.line_chart()`, `ax.pie()` |

### **Key Code Logic**

**1. Aggregation with Feature Engineering**
```python
monthly_result = df.groupby('Month').agg(
    avg_aqi=('AQI', 'mean'),
    avg_pm2_5=('PM2.5', 'mean'),
    days_count=('AQI', 'count'),
    unhealthy_days=('AQI_Bucket', lambda x: x.isin(['Poor','Very Poor','Severe']).sum())
)
*2. Dynamic Dashboard Filtering*
filtered_df = monthly_df[
    (monthly_df['Month'] >= pd.to_datetime(start_month)) &
    (monthly_df['Month'] <= pd.to_datetime(end_month))
]
*3. KPI Calculation using Numpy*
avg_aqi = np.mean(filtered_df['avg_aqi'])
worst_month = filtered_df.loc[filtered_df['avg_aqi'].idxmax()]
total_unhealthy = np.sum(filtered_df['unhealthy_days'])
---

## ⚙️ Installation

1. *Clone the repository*
   git clone https://github.com/remsha-work/Air_Quality_Analysis.git
   cd Air_Quality_Analysis
2. *Install dependencies*
   pip install pandas numpy matplotlib streamlit openpyxl
3. *Ensure dataset is present*
   `city.csv` should be in the root folder.

---

## 🚀 Usage

1. *Run data processing script*
   python analysis.py
   This generates `mumbai_analysis_output.xlsx` with processed monthly data.

2. *Launch dashboard*
   streamlit run dashboard.py
   Dashboard opens automatically at `http://localhost:8501`

3. *Interact:* Use dropdown filters to select date range. Switch tabs to view Trends, Pie Chart, Histogram, or Raw Data.

---

## 📊 Key Insights from Analysis

- *Data Scale:* Processed 29,000+ raw records into 60 actionable monthly insights
- *Trend Detection:* Dashboard auto-identifies if air quality improved or worsened using `iloc[0]` vs `iloc[-1]` comparison
- *Health Impact:* Quantifies exact number and percentage of unhealthy days using `isin()` + `sum()`
- *Distribution Analysis:* Histogram reveals most frequent AQI range; Pie chart shows category-wise breakdown

---

### 📸 Screenshots

_To add screenshots:_

1. *Take screenshot:* Run dashboard → Press `PrtSc` or `Win + Shift + S` → Save as PNG
2. *Upload to GitHub:*
   - GitHub repo me `screenshots` naam ka folder banao
   - `Add file > Upload files` click karke images upload karo
   - Example: `dashboard_main.png`, `pie_chart.png`
3. *Link in README:* Images upload hone ke baad ye likho:
### Main Dashboard
![Dashboard](screenshots/dashboard_main.png)

### AQI Trend Analysis
![Line Chart](screenshots/line_chart.png)

### Category Distribution
![Pie Chart](screenshots/pie_chart.png)
*Agar complicated lage to ye section abhi aise hi rehne do. Baad me add kar dena:*
> Screenshots will be added soon. Dashboard includes: KPI cards, Line chart for trends, Pie chart for categories, Histogram for distribution.

---

## 🔮 Future Scope

- [ ] Integrate ARIMA/Prophet model for AQI forecasting
- [ ] Add real-time API integration for live data updates
- [ ] Implement city comparison module: Mumbai vs Delhi vs Bangalore
- [ ] Deploy on Streamlit Community Cloud for public access
- [ ] Add correlation analysis between PM2.5, PM10, NO2, and AQI

---

### 👩‍💻 Author

*Remsha Ansari*
GitHub: [@remsha-work](https://github.com/remsha-work)
LinkedIn: [Connect with me](https://linkedin.com/in/your-profile)

---

## 📄 License

This project is open source and available under the MIT License.

