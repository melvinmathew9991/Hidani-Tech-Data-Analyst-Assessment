from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "cleaned_data.csv"

# =====================================================
# Page Config
# =====================================================

st.set_page_config(
    page_title="Hidani Tech Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# Custom CSS
# =====================================================

st.markdown("""
<style>

.block-container{
    padding-top:1rem;
    padding-left:2rem;
    padding-right:2rem;
    padding-bottom:1rem;
}

div[data-testid="metric-container"]{
    background:#1f2937;
    border-radius:12px;
    padding:18px;
    border:1px solid #3b3b3b;
    box-shadow:0px 3px 8px rgba(0,0,0,.25);
}

h1{
    color:white;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# Load Data
# =====================================================

@st.cache_data
def load_data():

    df = pd.read_csv(DATA_PATH)

    for col in ["Date","Conversion_Date","Payment_Due_Date"]:

        df[col] = pd.to_datetime(
            df[col],
            format="mixed",
            errors="coerce"
        )

    return df


df = load_data()

# =====================================================
# Title
# =====================================================

st.title("📊 Hidani Tech Sales Dashboard")

st.divider()

# =====================================================
# KPIs
# =====================================================

total_leads = len(df)

converted = (df["Outcome"]=="Converted").sum()

conversion_rate = round(converted/total_leads*100,2)

revenue = df["Amount"].fillna(0).sum()

k1,k2,k3,k4 = st.columns(4)

k1.metric("📌 Total Leads",f"{total_leads:,}")

k2.metric("✅ Converted",f"{converted:,}")

k3.metric("📈 Conversion Rate",f"{conversion_rate}%")

k4.metric("💰 Revenue",f"₹{revenue:,.0f}")

st.divider()

# =====================================================
# Data Preparation
# =====================================================

monthly_conversion = (
    df[df["Outcome"]=="Converted"]
    .groupby("Month_Number")
    .size()
    .reset_index(name="Converted Leads")
)

monthly_revenue = (
    df.groupby("Month_Number")["Amount"]
    .sum()
    .reset_index()
)

lead_source = (
    df[df["Outcome"]=="Converted"]
    .groupby("Lead_Source")
    .size()
    .reset_index(name="Conversions")
    .sort_values("Conversions",ascending=False)
)

associate = (
    df[df["Outcome"]=="Converted"]
    .groupby("Associate_Name")
    .size()
    .reset_index(name="Conversions")
    .sort_values("Conversions",ascending=False)
    .head(10)
)

# =====================================================
# Plotly Charts
# =====================================================

fig_conversion = px.line(

    monthly_conversion,

    x="Month_Number",

    y="Converted Leads",

    markers=True,

    title="Monthly Converted Leads",

    color_discrete_sequence=["#00E5FF"]

)

fig_conversion.update_layout(height=350)

fig_revenue = px.bar(

    monthly_revenue,

    x="Month_Number",

    y="Amount",

    title="Monthly Revenue",

    color="Amount",

    color_continuous_scale="Greens"

)

fig_revenue.update_layout(height=350,coloraxis_showscale=False)

fig_source = px.bar(

    lead_source,

    x="Conversions",

    y="Lead_Source",

    orientation="h",

    title="Lead Source Performance",

    color="Conversions",

    color_continuous_scale="Oranges"

)

fig_source.update_layout(

    height=350,

    coloraxis_showscale=False,

    yaxis=dict(categoryorder="total ascending")

)

fig_associate = px.bar(

    associate,

    x="Conversions",

    y="Associate_Name",

    orientation="h",

    title="Top 10 Associates",

    color="Conversions",

    color_continuous_scale="Purples"

)

fig_associate.update_layout(

    height=350,

    coloraxis_showscale=False,

    yaxis=dict(categoryorder="total ascending")

)

# =====================================================
# Dashboard Layout
# =====================================================

left,right = st.columns(2)

with left:

    st.plotly_chart(
        fig_conversion,
        width="stretch"
    )

with right:

    st.plotly_chart(
        fig_revenue,
        width="stretch"
    )

left,right = st.columns(2)

with left:

    st.plotly_chart(
        fig_source,
        width="stretch"
    )

with right:

    st.plotly_chart(
        fig_associate,
        width="stretch"
    )

st.divider()

# =====================================================
# Insights
# =====================================================

best_source = lead_source.iloc[0]["Lead_Source"]

best_associate = associate.iloc[0]["Associate_Name"]

a,b,c = st.columns(3)

with a:

    st.success(
        f"🏆 **Best Lead Source**\n\n{best_source}"
    )

with b:

    st.success(
        f"⭐ **Best Associate**\n\n{best_associate}"
    )

with c:

    st.info(
        f"💰 **Revenue**\n\n₹{revenue:,.0f}"
    )

st.caption("Prepared by Melvin Mathew | Hidani Tech Data Analyst Assessment")