import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="NOC Analysis - Manoj", page_icon="📊")

st.title("📊 Nepal NOC Data Analysis (2021-2025)")
st.subheader("Where Do Nepali Students Actually Go? Data, Not Agent Stories")
st.write("Made by Manoj Chaudhary | BCA | Aspiring Data Engineer")
st.write("Source: Ministry of Education, Nepal (NOC Data) - For learning purpose, based on official reports.")

st.divider()

# Load data
df = pd.read_csv('noc_data.csv')

# Filter
st.sidebar.header("Filter")
country_filter = st.sidebar.multiselect("Select Countries:", df['Country'].unique(), default=["Australia", "Japan", "Germany", "Canada"])
year_filter = st.sidebar.slider("Select Year Range:", 2021, 2025, (2021, 2025))

filtered = df[(df['Country'].isin(country_filter)) & (df['Year'] >= year_filter[0]) & (df['Year'] <= year_filter[1])]

st.subheader("📋 Raw Data")
st.dataframe(filtered, use_container_width=True)

st.divider()

# Metrics
col1, col2, col3 = st.columns(3)
total_2025 = df[df['Year'] == 2025]['NOC_Issued'].sum()
col1.metric("Total NOCs 2025", f"{total_2025:,}")
germany_2021 = df[(df['Country'] == 'Germany') & (df['Year'] == 2021)]['NOC_Issued'].values[0]
germany_2025 = df[(df['Country'] == 'Germany') & (df['Year'] == 2025)]['NOC_Issued'].values[0]
growth = int(((germany_2025 - germany_2021) / germany_2021) * 100)
col2.metric("Germany Growth", f"+{growth}%")
col3.metric("Top Country 2025", "Australia (32,000)")

st.divider()

st.subheader("📈 Total NOCs Per Year")
yearly = df.groupby('Year')['NOC_Issued'].sum()
st.line_chart(yearly)

st.subheader("🇩🇪 Germany Growth - 467% in 4 Years")
germany = df[df['Country'] == 'Germany']
st.bar_chart(germany.set_index('Year')['NOC_Issued'])

st.subheader("🏆 Top Countries in 2025")
df2025 = df[df['Year'] == 2025].sort_values('NOC_Issued', ascending=False)
st.bar_chart(df2025.set_index('Country')['NOC_Issued'])

st.subheader("📊 All Countries Comparison (2021-2025)")
pivot = df.pivot(index='Year', columns='Country', values='NOC_Issued')
st.line_chart(pivot)

st.divider()

st.subheader("📈 Key Findings")
st.write("✅ **Germany grew 467% in 4 years:** 1,500 (2021) → 8,500 (2025)")
st.write("✅ **Australia dropped:** 55,000 (2023) → 32,000 (2025) due to visa strictness")
st.write("✅ **Japan is now almost equal to Australia:** 30,000 NOCs in 2025")
st.write("✅ **UK and USA are stable, Germany is the rising destination**")
st.write("✅ **Total NOCs peaked in 2023, then dropped**")

st.divider()
st.write("**Why I built this:** This data proves why I want to study in Germany / Europe — Germany is growing because of tuition-free public universities and Data Science jobs, not because of agents.")
st.write("**GitHub:** github.com/manoj2002-data | **Portfolio:** manoj-chaudhary.com.np")