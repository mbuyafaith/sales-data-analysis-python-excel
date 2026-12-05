import pandas as pd

df = pd.read_csv("sales-data.csv")

print("=== SALES DATA ANALYSIS - Faith Mbuya ===")
print("")

print("--- 1. DATA OVERVIEW ---")
print(f"Total Rows: {len(df)}")
print(f"Total Columns: {len(df.columns)}")
print(f"Missing Values:\n{df.isnull().sum()}")
print("")

print("--- 2. TOTAL SALES ---")
total_sales = df["Total_Sales"].sum()
print(f"Total Sales: KSh {total_sales:,}")
print(f"Total Units Sold: {df['Units_Sold'].sum()}")
print(f"Average Sale: KSh {df['Total_Sales'].mean():,.0f}")
print("")

print("--- 3. SALES BY CATEGORY ---")
by_category = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False)
print(by_category)
print("")

print("--- 4. SALES BY REGION ---")
by_region = df.groupby("Region")["Total_Sales"].sum().sort_values(ascending=False)
print(by_region)
print("")

print("--- 5. SALES BY PRODUCT ---")
by_product = df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False)
print(by_product)
print("")

print("--- 6. SALES BY SALESPERSON ---")
by_person = df.groupby("Salesperson")["Total_Sales"].sum().sort_values(ascending=False)
print(by_person)
print("")

print("--- 7. KEY INSIGHTS ---")
best_product = by_product.index[0]
best_region = by_region.index[0]
best_person = by_person.index[0]
print(f"1. Best Product: {best_product} - KSh {by_product.iloc[0]:,}")
print(f"2. Best Region: {best_region} - KSh {by_region.iloc[0]:,}")
print(f"3. Best Salesperson: {best_person} - KSh {by_person.iloc[0]:,}")

summary = pd.DataFrame({
    "Category": by_category.index,
    "Total_Sales": by_category.values
})
summary.to_excel("summary-by-category.xlsx", index=False)
print("")
print("Saved: summary-by-category.xlsx")
print("Done! Use this for Power BI / Excel charts.")
