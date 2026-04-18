# Air Quality Analysis for Mumbai
# Made by: Remsha Ansari
# Date: 18-Apr-2026

import pandas as pd
import numpy as np

print("Program starting...")

df = pd.read_csv('city.csv')
print("File read complete. Total rows:", len(df))

mumbai_data = df[df['City'] == 'Mumbai']
print("Total Mumbai rows:", len(mumbai_data))

mumbai_data = mumbai_data[mumbai_data['AQI'].notna()]
print("Rows with AQI value:", len(mumbai_data))

mumbai_data['Date'] = pd.to_datetime(mumbai_data['Date'])
mumbai_data['Month'] = mumbai_data['Date'].dt.to_period('M')

print("Calculating monthly average...")
monthly_group = mumbai_data.groupby('Month')

# FIX: Added unhealthy_days calculation here
monthly_result = monthly_group.agg(
    avg_aqi=('AQI', 'mean'),
    avg_pm2_5=('PM2.5', 'mean'),
    days_count=('AQI', 'count'),
    unhealthy_days=('AQI_Bucket', lambda x: x.isin(['Poor','Very Poor','Severe']).sum())
)
# lambda x: x.isin([...]).sum() kya karta hai:
# 1. isin() check karta hai har row me Poor/Very Poor/Severe hai ya nahi
# 2. True = 1, False = 0 banta hai
# 3. sum() sab 1 ko jod deta hai = total unhealthy days that month

monthly_result['avg_aqi'] = monthly_result['avg_aqi'].round(0)
monthly_result['avg_pm2_5'] = monthly_result['avg_pm2_5'].round(1)
monthly_result = monthly_result.reset_index()

print("Counting AQI buckets...")
bucket_count = mumbai_data['AQI_Bucket'].value_counts()
bucket_result = bucket_count.reset_index()
bucket_result.columns = ['AQI_Bucket', 'total_days']
total = bucket_result['total_days'].sum()
bucket_result['percent'] = (bucket_result['total_days'] / total * 100).round(1)

print("Creating Excel file...")
with pd.ExcelWriter('mumbai_analysis_output.xlsx') as writer:
    monthly_result.to_excel(writer, sheet_name='Monthly_Data', index=False)
    bucket_result.to_excel(writer, sheet_name='Bucket_Data', index=False)

print("Done! File created: mumbai_analysis_output.xlsx")