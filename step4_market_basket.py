import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import networkx as nx
from mlxtend.frequent_patterns import apriori, association_rules

sns.set_theme(style="whitegrid")
plt.rcParams["figure.dpi"] = 150

# 1. Load cleaned dataset
df = pd.read_csv("data/cleaned_transactions.csv")

# 2. Create one-hot encoded basket matrix (Transaction_ID x Item)
basket = (
    df.groupby(["Transaction_ID", "Item"])["Quantity"]
    .sum()
    .unstack()
    .fillna(0)
)

# Convert quantities to boolean (True if item bought, False otherwise)
basket_bool = basket > 0

# 3. Run Apriori algorithm to find frequent itemsets
frequent_itemsets = apriori(basket_bool, min_support=0.03, use_colnames=True)
frequent_itemsets = frequent_itemsets.sort_values(by="support", ascending=False)

# 4. Generate Association Rules
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1.0)
rules = rules.sort_values(by=["lift", "confidence"], ascending=False).reset_index(drop=True)

# Format frozensets into clean readable strings
rules["antecedents_str"] = rules["antecedents"].apply(lambda x: ", ".join(sorted(list(x))))
rules["consequents_str"] = rules["consequents"].apply(lambda x: ", ".join(sorted(list(x))))

# Save rules to CSV
rules_to_save = rules[[
    "antecedents_str", "consequents_str",
    "support", "confidence", "lift", "leverage", "conviction"
]].rename(columns={
    "antecedents_str": "Antecedents",
    "consequents_str": "Consequents"
})

rules_to_save.to_csv("outputs/association_rules.csv", index=False)

print("=== MARKET BASKET ANALYSIS SUMMARY ===")
print(f"Frequent itemsets found: {len(frequent_itemsets)}")
print(f"Association rules generated: {len(rules_to_save)}\n")
print("Top 10 Association Rules (sorted by Lift):")
print(rules_to_save[["Antecedents", "Consequents", "support", "confidence", "lift"]].head(10).to_string(index=False))

# --- CHART 5: Support vs. Confidence (colored by Lift) ---
plt.figure(figsize=(9, 6))
scatter = plt.scatter(
    rules["support"],
    rules["confidence"],
    c=rules["lift"],
    s=rules["lift"] * 40,
    cmap="viridis",
    alpha=0.75,
    edgecolors="black",
    linewidth=0.5
)
plt.colorbar(scatter, label="Lift")
plt.title("Association Rules: Support vs. Confidence (Size & Color = Lift)", fontsize=13, fontweight="bold")
plt.xlabel("Support")
plt.ylabel("Confidence")
plt.tight_layout()
plt.savefig("outputs/charts/05_support_confidence_lift.png")
plt.close()

# --- CHART 6: NetworkX Graph of Top 15 Single-Item Rules ---
# Filter to 1-to-1 item rules for a clean, readable graph
single_rules = rules[
    (rules["antecedents"].apply(len) == 1) &
    (rules["consequents"].apply(len) == 1)
].head(15)

G = nx.DiGraph()
for _, row in single_rules.iterrows():
    G.add_edge(row["antecedents_str"], row["consequents_str"], weight=round(row["lift"], 2))

plt.figure(figsize=(11, 8))
pos = nx.spring_layout(G, k=1.2, seed=42)

nx.draw_networkx_nodes(G, pos, node_size=2600, node_color="#4C72B0", alpha=0.9)
nx.draw_networkx_labels(G, pos, font_size=9, font_color="white", font_weight="bold")
nx.draw_networkx_edges(
    G, pos,
    edge_color="#555555",
    arrows=True,
    arrowsize=18,
    width=1.8,
    connectionstyle="arc3,rad=0.12"
)

edge_labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8, font_color="#D9534F")

plt.title("Top 15 Product Association Network (Edge Labels = Lift)", fontsize=14, fontweight="bold")
plt.axis("off")
plt.tight_layout()
plt.savefig("outputs/charts/06_association_network_graph.png")
plt.close()

print("\nRules saved to: outputs/association_rules.csv")
print("Charts saved to: outputs/charts/05_support_confidence_lift.png and 06_association_network_graph.png")