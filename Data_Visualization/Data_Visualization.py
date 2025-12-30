# CodeAlpha DATA VISUALIZATION PROJECT
# Author: Pranjal Tiwari
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# SETTINGS
sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

# CREATE VISUALS FOLDER
if not os.path.exists("visuals"):
    os.makedirs("visuals")

# LOAD DATA
df = pd.read_csv("superstore.csv", encoding="latin1")
print("✅ Dataset loaded successfully")

# DATA INFO
print("\n📌 Dataset Info:")
print(df.info())

print("\n📌 Missing Values:")
print(df.isnull().sum())

# VISUALIZATION 1: SALES BY CATEGORY
plt.figure()
category_sales = df.groupby("Category")["Sales"].sum().sort_values()

sns.barplot(
    x=category_sales.values,
    y=category_sales.index
)

plt.title("Total Sales by Category")
plt.xlabel("Sales")
plt.ylabel("Category")

plt.tight_layout()
plt.savefig("visuals/sales_by_category.png")
plt.show()

# VISUALIZATION 2: PROFIT BY REGION
plt.figure()
region_profit = df.groupby("Region")["Profit"].sum()

sns.barplot(
    x=region_profit.index,
    y=region_profit.values
)

plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")

plt.tight_layout()
plt.savefig("visuals/profit_by_region.png")
plt.show()

# VISUALIZATION 3: SALES BY SEGMENT
plt.figure()
segment_sales = df.groupby("Segment")["Sales"].sum()

sns.barplot(
    x=segment_sales.index,
    y=segment_sales.values
)

plt.title("Sales by Customer Segment")
plt.xlabel("Segment")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("visuals/sales_by_segment.png")
plt.show()

# VISUALIZATION 4: SALES VS PROFIT
plt.figure()

sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    hue="Category"
)

plt.title("Sales vs Profit Analysis")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.tight_layout()
plt.savefig("visuals/sales_vs_profit.png")
plt.show()

# VISUALIZATION 5: TOP 10 SUB-CATEGORIES
plt.figure()
top_sub = (
    df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

sns.barplot(
    x=top_sub.values,
    y=top_sub.index
)

plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Sales")
plt.ylabel("Sub-Category")

plt.tight_layout()
plt.savefig("visuals/top_subcategories.png")
plt.show()

# COMPLETION MESSAGE
print("\n🎉 PROJECT COMPLETED SUCCESSFULLY!")
print("📂 Check the 'visuals' folder for saved charts.")
