import streamlit as st
import pandas as pd
import os

# Page configuration
st.set_page_config(
    page_title="Market Basket Analysis Dashboard",
    page_icon="🛒",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    tx_df = pd.read_csv("data/cleaned_transactions.csv")
    rules_df = pd.read_csv("outputs/association_rules.csv")
    return tx_df, rules_df

tx_df, rules_df = load_data()

# Header
st.title("🛒 Market Basket Analysis Dashboard")
st.markdown("**CODTECH Data Science & Analytics Internship — Project 12 | By Anushri Sawant (CIS1699)**")
st.divider()

# Top KPIs
total_revenue = tx_df["Total_Price"].sum()
total_txns = tx_df["Transaction_ID"].nunique()
avg_basket = total_revenue / total_txns
total_rules = len(rules_df)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Transactions", f"{total_txns:,}")
col3.metric("Avg Basket Value", f"₹{avg_basket:,.2f}")
col4.metric("Association Rules", f"{total_rules}")

st.divider()

# Sidebar Filters
st.sidebar.header("🔍 Filter Association Rules")
min_support = st.sidebar.slider("Minimum Support", 0.0, float(rules_df["support"].max()), 0.03, 0.01)
min_confidence = st.sidebar.slider("Minimum Confidence", 0.0, 1.0, 0.30, 0.05)
min_lift = st.sidebar.slider("Minimum Lift", 1.0, float(rules_df["lift"].max()), 1.2, 0.1)

filtered_rules = rules_df[
    (rules_df["support"] >= min_support) &
    (rules_df["confidence"] >= min_confidence) &
    (rules_df["lift"] >= min_lift)
].sort_values(by="lift", ascending=False)

# --- SECTION 1: Product Recommender ---
st.subheader("💡 Smart Product Recommender (Frequently Bought Together)")
all_items = sorted(tx_df["Item"].unique())
selected_item = st.selectbox("Select a product a customer adds to their cart:", all_items)

# Find rules where selected_item is in Antecedents
recs = rules_df[rules_df["Antecedents"].str.contains(rf"\b{selected_item}\b", regex=True)]
recs = recs.sort_values(by=["lift", "confidence"], ascending=False).head(5)

if not recs.empty:
    st.success(f"Customers who buy **{selected_item}** also frequently buy:")
    st.dataframe(
        recs[["Antecedents", "Consequents", "support", "confidence", "lift"]].style.format({
            "support": "{:.3f}",
            "confidence": "{:.2%}",
            "lift": "{:.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )
else:
    st.info(f"No strong bundle rules found for {selected_item} at the current threshold.")

st.divider()

# --- SECTION 2: Filtered Rules Table ---
st.subheader(f"📊 Filtered Association Rules ({len(filtered_rules)} rules matched)")
st.dataframe(
    filtered_rules[["Antecedents", "Consequents", "support", "confidence", "lift"]].style.format({
        "support": "{:.3f}",
        "confidence": "{:.2%}",
        "lift": "{:.2f}"
    }),
    use_container_width=True,
    hide_index=True
)

st.divider()

# --- SECTION 3: Visual Insights Gallery ---
st.subheader("📈 EDA & Market Basket Visualizations")
chart_col1, chart_col2 = st.columns(2)

chart_files = [
    ("outputs/charts/01_top_selling_items.png", "Top 10 Most Frequently Purchased Items"),
    ("outputs/charts/02_monthly_revenue_trend.png", "Monthly Revenue Trend"),
    ("outputs/charts/05_support_confidence_lift.png", "Support vs. Confidence (Lift)"),
    ("outputs/charts/06_association_network_graph.png", "Product Association Network Graph")
]

for idx, (path, caption) in enumerate(chart_files):
    if os.path.exists(path):
        if idx % 2 == 0:
            chart_col1.image(path, caption=caption, use_container_width=True)
        else:
            chart_col2.image(path, caption=caption, use_container_width=True)