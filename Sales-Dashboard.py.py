import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("2009.csv").drop(columns=['Unnamed: 0'])
sales_by_type = df.groupby('Item_Type')['Item_Outlet_Sales'].sum().sort_values(ascending=False)

# --- BAR CHART ---
plt.figure(figsize=(12, 6))
sns.barplot(
    x=sales_by_type.index,
    y=sales_by_type.values,
    palette="crest",
    hue=sales_by_type,
    legend=False
)
plt.title("Total Sales by Item Type", fontsize=16, fontweight='bold')
plt.xlabel("Item Type")
plt.ylabel("Total Sales")
plt.xticks(rotation=75)
# Data labels
for i, v in enumerate(sales_by_type.values):
    plt.text(i, v + max(sales_by_type.values)*0.01, f"{v:,.0f}", ha='center', va='bottom', fontsize=10)
plt.tight_layout()
plt.show()

# --- LINE CHART ---
plt.figure(figsize=(12, 6))
plt.plot(
    sales_by_type.index,
    sales_by_type.values,
    marker='o',
    color='teal',
    linewidth=2
)
plt.title("Sales Trend by Item Type", fontsize=16, fontweight='bold')
plt.xlabel("Item Type")
plt.ylabel("Total Sales")
plt.xticks(rotation=75)
plt.grid(True, linestyle='--', alpha=0.6)
# Data labels
for i, v in enumerate(sales_by_type.values):
    plt.text(i, v + max(sales_by_type.values)*0.01, f"{v:,.0f}", ha='center', va='bottom', fontsize=10)
plt.tight_layout()
plt.show()

# --- PIE CHART ---
plt.figure(figsize=(10, 10))
colors = sns.color_palette("Set3", n_colors=len(sales_by_type))
explode = [0.1 if i == 0 else 0 for i in range(len(sales_by_type))]
plt.pie(
    sales_by_type,
    labels=sales_by_type.index,
    autopct='%1.1f%%',
    startangle=140,
    colors=colors,
    explode=explode,
    shadow=True,
    wedgeprops={'edgecolor': 'white', 'linewidth': 1.2},
    textprops={'fontsize': 12}
)
plt.title("Sales Distribution by Item Type", fontsize=16, fontweight='bold')
plt.show()

