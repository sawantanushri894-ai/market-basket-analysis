# Market Basket Analysis

An end-to-end retail Market Basket Analysis project that uncovers **Frequently Bought Together** product bundles using Association Rule Mining (`mlxtend` Apriori), graph visualization (`NetworkX`), and an interactive **Streamlit** dashboard.

### Internship Details
- **Name:** Anushri Sawant
- **Intern ID:** CIS1699
- **Program:** CODTECH Data Science & Analytics Internship (4 Weeks)
- **Project:** Project 12 — Market Basket Analysis

---

## Key Results (from Dataset)
- **Total Revenue:** ₹1,228,240
- **Total Transactions:** 1,500 (Jan–Nov 2026)
- **Average Basket Value:** ₹818.83
- **Association Rules Generated:** 152

**Standout Product Bundles Discovered:**
| Antecedent (If Bought) | Consequent (Also Bought) | Support | Confidence | Lift |
| :--- | :--- | :---: | :---: | :---: |
| Lentils, Rice | Cooking Oil, Spices | 0.075 | 92.56% | 11.29 |
| Chips, Soda | Dip | 0.071 | 94.64% | 7.21 |
| Cooking Oil, Lentils, Rice | Spices | 0.075 | 99.12% | 6.95 |
| Butter, Cheese | Bread | 0.072 | 93.91% | 3.44 |
| Butter | Bread | 0.153 | 74.19% | 2.72 |

---

## Methods Used & How They Were Applied

1. **Data Generation (`src/step1_generate_data.py`)**
   - Built a 1,500-transaction retail CSV across 24 products and 5 cities using `pandas` and `numpy`.
   - Seeded realistic shopping combos plus intentional duplicates, missing values, and whitespace noise for cleaning practice.
2. **Data Cleaning (`src/step2_clean_data.py`)**
   - Removed missing `Transaction_ID`/`Item` rows, stripped whitespace (`"  Milk  "` → `"Milk"`), dropped exact duplicates, validated positive quantities/prices, and parsed dates into `data/cleaned_transactions.csv`.
3. **Exploratory Data Analysis (`src/step3_eda.py`)**
   - Computed core KPIs (revenue, transaction count, basket value) and exported 4 charts (`matplotlib` & `seaborn`): top-selling items, monthly revenue trend, basket size distribution, and revenue by city.
4. **Association Rule Mining (`src/step4_market_basket.py`)**
   - Transformed line-item data into a boolean **one-hot encoded matrix** (`Transaction_ID × Item`).
   - Ran **Apriori** (`mlxtend`, `min_support=0.03`) to find frequent itemsets and generated rules filtered by `lift >= 1.0`.
   - Exported rules to `outputs/association_rules.csv`, plotted Support vs. Confidence (`Lift` as color/size), and drew the top 15 1-to-1 item pairs as a **NetworkX** directed graph.
5. **Interactive Dashboard (`dashboard/app.py`)**
   - Built with **Streamlit** featuring live KPIs, sidebar threshold sliders (Support, Confidence, Lift), a dropdown **"Smart Product Recommender"**, filterable rules table, and chart gallery.

---

## What I Learned
- **Support, Confidence & Lift in practice:** *Support* = how often a combo appears overall; *Confidence* = how likely B is bought given A; *Lift > 1* = items are bought together more often than by random chance (e.g., `Lentils, Rice → Cooking Oil, Spices` at `11.29x` lift).
- **Reshaping data matters:** Association algorithms don't work on raw transaction rows—pivoting into a boolean `Transaction × Item` matrix is the key preprocessing step.
- **Turning rules into product value:** Raw rule tables are noisy; adding threshold sliders and a cart-item dropdown turns statistical output into something usable for cross-selling, bundling, or shelf placement.
- **Debugging & tooling:** Handling real-world cleanup (whitespace, nulls, duplicates), setting up modular Python pipelines in VS Code, and running Streamlit via `python -m streamlit` when CLI shortcuts aren't on `PATH`.

---

## Tech Stack
`Python` · `Pandas` · `NumPy` · `Matplotlib` · `Seaborn` · `mlxtend` · `NetworkX` · `Streamlit`

---

## Folder Structure
```text
market-basket-analysis/
├── data/
│   ├── retail_transactions.csv
│   └── cleaned_transactions.csv
├── src/
│   ├── step1_generate_data.py
│   ├── step2_clean_data.py
│   ├── step3_eda.py
│   └── step4_market_basket.py
├── outputs/
│   ├── association_rules.csv
│   ├── charts/                 # 6 saved PNG visualizations
│   └── screenshots/            # Streamlit dashboard captures
├── dashboard/
│   └── app.py
└── README.md
```

---

## How to Run Locally
```bash
# 1. Install dependencies
pip install pandas numpy matplotlib seaborn mlxtend networkx streamlit

# 2. Run pipeline steps in order
python src/step1_generate_data.py
python src/step2_clean_data.py
python src/step3_eda.py
python src/step4_market_basket.py

# 3. Launch the Streamlit dashboard
python -m streamlit run dashboard/app.py
```

---

## Visuals
### Dashboard Screenshots
<img width="1600" height="879" alt="01_dashboard_overview" src="https://github.com/user-attachments/assets/b4c2eed9-4887-41ce-bc25-78a037411095" />

<img width="1600" height="877" alt="02_filtered_rules" src="https://github.com/user-attachments/assets/1ce0a472-5be5-4535-b976-9439b075d45d" />

<img width="1600" height="878" alt="03_eda_charts" src="https://github.com/user-attachments/assets/725754a9-4018-4cad-b64c-3ed95e23c6f1" />



