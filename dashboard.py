# Mumbai Air Quality Dashboard - Final Complete Version
# Made by: Remsha Ansari
# Run Command: streamlit run dashboard.py

# Step 1: Import all libraries
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# matplotlib is used for Pie Chart and Histogram because streamlit doesn't have them built-in

# Step 2: Page setup
st.set_page_config(
    page_title="Mumbai AQI Dashboard",
    page_icon="🌫️",
    layout="wide"
)

st.title("🌫️ Mumbai Air Quality Complete Analysis Dashboard")
st.write("Use filters below to explore data. Dashboard shows Line Chart, Bar Chart, Pie Chart, and Histogram.")

# Step 3: Load data using cache
@st.cache_data
def load_data():
    # @st.cache_data means load Excel once only. Makes dashboard fast.
    monthly_df = pd.read_excel('mumbai_analysis_output.xlsx', sheet_name='Monthly_Data')
    bucket_df = pd.read_excel('mumbai_analysis_output.xlsx', sheet_name='Bucket_Data')
    monthly_df['Month'] = pd.to_datetime(monthly_df['Month'])
    return monthly_df, bucket_df

monthly_df, bucket_df = load_data()

# Step 4: MAIN PAGE FILTERS - Not in sidebar
st.header("🔍 Select Date Range to Analyze")

filter_col1, filter_col2, filter_col3 = st.columns([2, 2, 1])

with filter_col1:
    month_list = monthly_df['Month'].dt.strftime('%Y-%m').tolist()
    # dt.strftime converts date to text like '2015-01' for dropdown
    start_month = st.selectbox("From Month:", options=month_list, index=0)

with filter_col2:
    end_month = st.selectbox("To Month:", options=month_list, index=len(month_list)-1)

with filter_col3:
    st.write("")
    st.write("")
    show_all = st.button("Show All Data")

# Step 5: Filter data using pandas
if show_all:
    filtered_df = monthly_df
    st.info("Showing complete data from start to end")
else:
    start_date = pd.to_datetime(start_month)
    end_date = pd.to_datetime(end_month)
    filtered_df = monthly_df[
        (monthly_df['Month'] >= start_date) & (monthly_df['Month'] <= end_date)
    ]
    # Boolean indexing: keeps rows where both conditions True

if len(filtered_df) == 0:
    st.error("⚠️ No data in selected range. Please change dates.")
    st.stop()

st.divider()

# Step 6: Summary Metrics using Numpy
st.header("📊 Summary Metrics")

m1, m2, m3, m4 = st.columns(4)

with m1:
    avg_aqi = np.mean(filtered_df['avg_aqi'])
    # np.mean calculates average using numpy
    st.metric("Average AQI", f"{round(avg_aqi, 0)}")

with m2:
    max_row = filtered_df.loc[filtered_df['avg_aqi'].idxmax()]
    # idxmax gives row number where AQI is maximum. loc gets that full row.
    st.metric(
        "Worst Month",
        max_row['Month'].strftime('%b %Y'),
        delta=f"AQI: {int(max_row['avg_aqi'])}",
        delta_color="inverse"
    )

with m3:
    min_row = filtered_df.loc[filtered_df['avg_aqi'].idxmin()]
    st.metric(
        "Best Month",
        min_row['Month'].strftime('%b %Y'),
        delta=f"AQI: {int(min_row['avg_aqi'])}",
        delta_color="normal"
    )

with m4:
    total_unhealthy = np.sum(filtered_df['unhealthy_days'])
    total_days = np.sum(filtered_df['days_count'])
    percent = (total_unhealthy / total_days * 100).round(1)
    st.metric("Unhealthy Days", f"{int(total_unhealthy)}", delta=f"{percent}% of total")

st.divider()

# Step 7: ALL CHARTS IN TABS
tab1, tab2, tab3, tab4 = st.tabs(["📈 Line Chart - Trends", "🥧 Pie Chart - Categories", "📊 Histogram - Distribution", "📋 Data Table"])

with tab1:
    st.subheader("Monthly AQI & PM2.5 Trend - Line Chart")
    st.write("This line chart shows how pollution changed over time in Mumbai.")

    # Story using pandas
    if len(filtered_df) > 1:
        change = filtered_df.iloc[-1]['avg_aqi'] - filtered_df.iloc[0]['avg_aqi']
        if change > 10:
            st.warning(f"⚠️ AQI increased by {int(change)} points. Trend is getting worse.")
        elif change < -10:
            st.success(f"✅ AQI decreased by {int(abs(change))} points. Trend is improving.")
        else:
            st.info("➡️ AQI remained stable in selected period.")

    st.line_chart(filtered_df.set_index('Month')[['avg_aqi', 'avg_pm2_5']])
    # set_index makes Month the X-axis. We pass 2 columns so 2 lines appear.

with tab2:
    st.subheader("AQI Category Split - Pie Chart")
    st.write("This pie chart shows what percent of days were Good, Poor, Severe etc.")

    pie_col1, pie_col2 = st.columns([1.5, 1])
    # 1.5:1 ratio gives more space to chart, less overlap

    with pie_col1:
        # FIX: Use figsize and legend to avoid overlap
        fig1, ax1 = plt.subplots(figsize=(6, 6))
        # figsize=(6,6) makes chart bigger so text doesn't overlap

        wedges, texts, autotexts = ax1.pie(
            bucket_df['total_days'],
            autopct='%1.1f%%',
            startangle=90,
            textprops={'fontsize': 10}
            # textprops sets font size smaller so no overlap
        )
        # We don't put labels= inside pie. We use legend instead.

        ax1.legend(
            wedges,
            bucket_df['AQI_Bucket'],
            title="Categories",
            loc="center left",
            bbox_to_anchor=(1, 0, 0.5, 1)
            # legend puts all names in a box outside the pie. No overlap now.
        )

        ax1.axis('equal') # Makes pie chart circular
        ax1.set_title("Overall AQI Category Distribution")
        st.pyplot(fig1)
        # st.pyplot displays matplotlib figure in streamlit

    with pie_col2:
        st.write("#### Data for Pie Chart")
        st.dataframe(bucket_df[['AQI_Bucket', 'total_days', 'percent']], hide_index=True)

with tab3:
    st.subheader("AQI Value Distribution - Histogram")
    st.write("Histogram shows how many months had AQI in which range. Tall bar = more months in that range.")

    fig2, ax2 = plt.subplots(figsize=(8, 4))
    # figsize=(8,4) makes histogram wide and short

    ax2.hist(
        filtered_df['avg_aqi'],
        bins=10,
        color='skyblue',
        edgecolor='black'
    )
    # ax2.hist() creates histogram
    # filtered_df['avg_aqi'] = data to plot
    # bins=10 means divide AQI range into 10 parts
    # color and edgecolor make it look better

    ax2.set_xlabel('Average AQI Value')
    # set_xlabel sets X-axis name
    ax2.set_ylabel('Number of Months')
    # set_ylabel sets Y-axis name
    ax2.set_title('How Often Different AQI Values Occurred')
    ax2.grid(axis='y', alpha=0.3)
    # grid adds light horizontal lines for easy reading

    st.pyplot(fig2)

    # Add explanation using pandas
    most_common_range = pd.cut(filtered_df['avg_aqi'], bins=10).value_counts().idxmax()
    # pd.cut divides AQI into 10 ranges. value_counts counts months in each range.
    # idxmax finds which range had most months.
    st.info(f"📌 Most months had AQI in range: {most_common_range}")

with tab4:
    st.subheader("Filtered Raw Data Table")
    st.write(f"Data from {start_month} to {end_month}. Total rows: {len(filtered_df)}")
    st.dataframe(filtered_df, use_container_width=True)

    csv = filtered_df.to_csv(index=False)
    st.download_button(
        "📥 Download CSV",
        data=csv,
        file_name=f'mumbai_aqi_{start_month}_to_{end_month}.csv'
    )

st.divider()
st.write("**Data Format Used:** CSV → Pandas DataFrame → Excel → Streamlit Dashboard")
st.write("**Libraries:** pandas for data, numpy for math, matplotlib for pie+histogram, streamlit for web")
st.write("Project made by Remsha Ansari | Junior data analysis and business understanding")