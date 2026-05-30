import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Michigan Reglazing Demand",
    page_icon="🛁",
    layout="wide"
)

st.title("🛁 Michigan Bathtub Reglazing Demand")
st.write("Simple search-interest report for bathtub reglazing/refinishing demand across Michigan markets.")

# Load data
df = pd.read_csv("michigan_reglazing_full_region_predictions.csv")
df = df.sort_values(by="Interest", ascending=False)

# Main metrics
top_region = df.iloc[0]["Region"]
top_score = int(df.iloc[0]["Interest"])
top_prediction = df.iloc[0]["Prediction"]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Top Market", top_region)

with col2:
    st.metric("Top Score", top_score)

with col3:
    st.metric("Prediction", top_prediction)

st.divider()

# Clean bar chart
st.subheader("Market Demand Ranking")

chart = px.bar(
    df,
    x="Interest",
    y="Region",
    orientation="h",
    text="Interest",
    title="Michigan Reglazing Search Interest by Region"
)

chart.update_layout(
    yaxis={"categoryorder": "total ascending"},
    height=500,
    margin=dict(l=20, r=20, t=60, b=20)
)

st.plotly_chart(chart, use_container_width=True)

st.divider()

# Flint callout
st.subheader("📍 Flint Market Included")

flint_region = df[df["Region"].str.contains("Flint", case=False, na=False)]

if not flint_region.empty:
    flint_name = flint_region.iloc[0]["Region"]
    flint_score = int(flint_region.iloc[0]["Interest"])
    flint_prediction = flint_region.iloc[0]["Prediction"]

    f1, f2, f3 = st.columns(3)

    with f1:
        st.metric("Flint Region", flint_name)

    with f2:
        st.metric("Flint Score", flint_score)

    with f3:
        st.metric("Flint Prediction", flint_prediction)

    st.info(
        f"Flint is included under **{flint_name}** in Google Trends. "
        "This means the data represents Flint and surrounding nearby markets, not Flint city alone."
    )
else:
    st.warning("Flint was not found in the current Google Trends regional data.")

st.divider()

# Table
st.subheader("Full Data Table")
st.dataframe(df, use_container_width=True, hide_index=True)

st.divider()

# Client summary
st.subheader("Client Summary")

st.success(
    f"The strongest market in this test is **{top_region}** with a search-interest score of **{top_score}**. "
    "This market should be considered a strong first target for local SEO, city landing pages, "
    "Google Business Profile content, and backlink building."
)

st.info(
    "Accuracy note: This data is based on Google Trends search-interest signals. "
    "It should be used as directional market research, not exact search volume or guaranteed customer demand. "
    "The next step is to validate with competitor research, review counts, keyword tools, and actual lead tracking."
)
