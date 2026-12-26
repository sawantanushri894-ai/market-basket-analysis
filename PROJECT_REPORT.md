# Project Report: Market Basket Analysis

| Field | Details |
| :--- | :--- |
| **Intern Name** | Anushri Sawant |
| **Intern ID** | CIS1699 |
| **Program** | CODTECH Data Science & Analytics Internship |
| **Duration** | 4 Weeks |
| **Project Title** | Project 12 — Market Basket Analysis |
| **Repository** | `market-basket-analysis` |

---

## 1. Objective
To analyze retail transaction data using Association Rule Mining and uncover **Frequently Bought Together** product relationships that support cross-selling, bundle promotions, and smarter shelf/cart placement—delivered alongside an interactive **Streamlit** dashboard.

---

## 2. Dataset & Preprocessing
- **Source & Structure (`data/retail_transactions.csv`):** A generated retail dataset (`src/step1_generate_data.py`) containing **1,500 unique transactions** across **24 products**, **5 cities** (Mumbai, Pune, Bengaluru, Delhi, Hyderabad), and **4 payment methods** (UPI, Credit Card, Debit Card, Cash), spanning **January–November 2026**.
- **Data Quality Issues Seeded:** 15 duplicate rows, 10 missing `Item` entries, and 20 rows with leading/trailing whitespace (e.g., `"  Milk  "`).
- **Cleaning Pipeline (`src/step2_clean_data.py`):**
  1. Dropped rows with missing `Transaction_ID` or `Item`.
  2. Stripped leading/trailing whitespace across all categorical text columns.
  3. Removed exact duplicate rows and reset the index.
  4. Converted `Date` to datetime, filtered positive quantities/unit prices, and recalculated `Total_Price`.
  5. Exported the verified output to `data/cleaned_transactions.csv`.

---

## 3. Exploratory Data Analysis (EDA)
Script: `src/step3_eda.py` (outputs saved to `outputs/charts/`).

- **Total Revenue:** ₹1,228,240
- **Total Transactions:** 1,500
- **Average Basket Value:** ₹818.83
- **Top-Selling Items:** *Milk*, *Bread*, and *Cookies* led transaction frequency, followed by *Cheese*, *Butter*, *Sugar*, *Lentils*, *Coffee*, *Cooking Oil*, and *Pasta*.
- **Revenue Trend:** Monthly revenue peaked in **June 2026** (above ₹130,000), stayed elevated through July–August 2026, and dipped lowest in **April 2026** (below ₹95,000).
- **Saved Visualizations:**
  - `01_top_selling_items.png`
  - `02_monthly_revenue_trend.png`
  - `03_basket_size_distribution.png`
  - `04_revenue_by_city.png`

---

## 4. Methodology: Association Rule Mining
Script: `src/step4_market_basket.py` (using `mlxtend` and `NetworkX`).

1. **One-Hot Encoding:** Pivoted line-item transactions into a boolean `Transaction_ID × Item` basket matrix (`True` if bought, `False` otherwise).
2. **Frequent Itemset Mining:** Applied the **Apriori** algorithm with `min_support = 0.03` to extract recurring product combinations.
3. **Rule Generation:** Computed association rules filtered by `lift >= 1.0`, sorted by Lift and Confidence, and exported **152 rules** to `outputs/association_rules.csv`.
4. **Visualization:**
   - **Scatter Plot (`05_support_confidence_lift.png`):** Mapped Support vs. Confidence, encoding Lift via marker size and color.
   - **Network Graph (`06_association_network_graph.png`):** Rendered the top 15 single-item directed rules using `NetworkX`, revealing clear product clusters—**Personal Care** (*Soap, Shampoo, Conditioner*), **Snacks** (*Chips, Dip, Soda*), and **Cooking/Pantry** (*Spices, Rice, Pasta Sauce, Cooking Oil, Pasta*).

---

## 5. Key Association Rules Discovered

| Antecedent (If Bought) | Consequent (Also Bought) | Support | Confidence | Lift |
| :--- | :--- | :---: | :---: | :---: |
| Lentils, Rice | Cooking Oil, Spices | 0.075 | 92.56% | 11.29 |
| Cooking Oil, Spices | Lentils, Rice | 0.075 | 91.06% | 11.29 |
| Cooking Oil, Rice | Lentils, Spices | 0.075 | 91.80% | 11.20 |
| Chips, Soda | Dip | 0.071 | 94.64% | 7.21 |
| Cooking Oil, Lentils, Rice | Spices | 0.075 | 99.12% | 6.95 |
| Butter | Bread, Cheese | 0.072 | 34.84% | 4.51 |
| Butter, Cheese | Bread | 0.072 | 93.91% | 3.44 |
| Butter, Milk | Bread | 0.081 | 90.30% | 3.31 |
| Pasta Sauce | Cheese | 0.093 | 64.35% | 3.06 |
| Butter | Bread | 0.153 | 74.19% | 2.72 |

---

## 6. Interactive Dashboard
Built in **`dashboard/app.py`** using **Streamlit** (screenshots embedded in `README.md`):
- **KPI Header:** Displays Total Revenue, Total Transactions, Average Basket Value, and Total Rules.
- **Sidebar Threshold Sliders:** Real-time filtering by minimum **Support**, **Confidence**, and **Lift**.
- **Smart Product Recommender:** Cart-item dropdown returning the top 5 *Frequently Bought Together* recommendations ranked by Lift and Confidence.
- **Visualization Gallery:** Displays the saved EDA and Market Basket `.png` charts inside the app.

---

## 7. Actionable Business Recommendations
- **Meal & Pantry Bundling:** Offer combo pricing on **Rice + Lentils + Cooking Oil + Spices** (up to `11.29×` lift) and **Pasta + Pasta Sauce + Cheese**.
- **Impulse & Snack Cross-Selling:** Place **Dip** alongside **Chips and Soda** (`94.64%` confidence for `Chips, Soda → Dip`).
- **Cart Add-On Prompts:** Trigger automated add-on suggestions for **Bread** and **Cheese/Milk** whenever customers add **Butter** to their cart (e.g., `74.19%` confidence for `Butter → Bread`).
- **Personal Care Kits:** Package **Shampoo + Conditioner + Soap** as a ready-to-buy hygiene bundle.

---

## 8. Learnings & Future Scope
- **Key Learnings:** Hands-on understanding of Support, Confidence, and Lift; reshaping transactional data into boolean basket matrices; cleaning real-world formatting anomalies; building reproducible Python scripts; and turning statistical rules into an interactive business tool with Streamlit.
- **Future Enhancements:** Test **FP-Growth** for faster rule mining on large-scale retail datasets (e.g., Instacart or UCI Online Retail), add city/season-segmented rules, and deploy the Streamlit app publicly via Streamlit Community Cloud.
