import pandas as pd

file_path = "data/project_supply_chain_data.csv"

# Load main supply chain table
df = pd.read_csv(file_path, skiprows=4)

print("========== SUPPLY CHAIN EDA ==========")

# 1. Overall KPIs
print("\n--- OVERALL KPIs ---")
print("Total SKUs:", df["SKU"].nunique())
print("Total Products Sold:", df["Number of products sold"].sum())
print("Total Revenue:", round(df["Revenue generated"].sum(), 2))
print("Average Revenue per SKU:", round(df["Revenue generated"].mean(), 2))
print("Average Shipping Cost:", round(df["Shipping costs"].mean(), 2))
print("Average Manufacturing Cost:", round(df["Manufacturing costs"].mean(), 2))
print("Average Defect Rate:", round(df["Defect rates"].mean(), 2))
print("Average Shipping Time:", round(df["Shipping times"].mean(), 2))
print("Average Lead Time:", round(df["Lead times"].mean(), 2))


# 2. Product Type Analysis
print("\n--- PRODUCT TYPE ANALYSIS ---")

product_analysis = df.groupby("Product type").agg(
    SKUs=("SKU", "nunique"),
    Products_Sold=("Number of products sold", "sum"),
    Revenue=("Revenue generated", "sum"),
    Avg_Price=("Price", "mean"),
    Avg_Stock=("Stock levels", "mean"),
    Avg_Defect_Rate=("Defect rates", "mean"),
    Avg_Shipping_Time=("Shipping times", "mean"),
    Avg_Manufacturing_Cost=("Manufacturing costs", "mean")
).round(2)

print(product_analysis.sort_values("Revenue", ascending=False))


# 3. Top 10 Products by Revenue
print("\n--- TOP 10 PRODUCTS BY REVENUE ---")

top_products = df[
    ["SKU", "Product type", "Price",
     "Number of products sold", "Revenue generated",
     "Stock levels", "Defect rates"]
].sort_values("Revenue generated", ascending=False).head(10)

print(top_products.to_string(index=False))


# 4. Supplier Analysis
print("\n--- SUPPLIER ANALYSIS ---")

supplier_analysis = df.groupby("Supplier name").agg(
    SKUs=("SKU", "nunique"),
    Products_Sold=("Number of products sold", "sum"),
    Revenue=("Revenue generated", "sum"),
    Avg_Stock=("Stock levels", "mean"),
    Avg_Lead_Time=("Lead times", "mean"),
    Avg_Shipping_Cost=("Shipping costs", "mean"),
    Avg_Defect_Rate=("Defect rates", "mean")
).round(2)

print(supplier_analysis.sort_values("Revenue", ascending=False))


# 5. Transportation Analysis
print("\n--- TRANSPORTATION ANALYSIS ---")

transport_analysis = df.groupby("Transportation modes").agg(
    Shipments=("SKU", "count"),
    Revenue=("Revenue generated", "sum"),
    Avg_Shipping_Time=("Shipping times", "mean"),
    Avg_Shipping_Cost=("Shipping costs", "mean"),
    Avg_Total_Cost=("Costs", "mean")
).round(2)

print(transport_analysis.sort_values("Revenue", ascending=False))


# 6. Route Analysis
print("\n--- ROUTE ANALYSIS ---")

route_analysis = df.groupby("Routes").agg(
    Shipments=("SKU", "count"),
    Revenue=("Revenue generated", "sum"),
    Avg_Shipping_Time=("Shipping times", "mean"),
    Avg_Shipping_Cost=("Shipping costs", "mean"),
    Avg_Total_Cost=("Costs", "mean")
).round(2)

print(route_analysis.sort_values("Revenue", ascending=False))


# 7. Shipping Carrier Analysis
print("\n--- SHIPPING CARRIER ANALYSIS ---")

carrier_analysis = df.groupby("Shipping carriers").agg(
    Shipments=("SKU", "count"),
    Revenue=("Revenue generated", "sum"),
    Avg_Shipping_Time=("Shipping times", "mean"),
    Avg_Shipping_Cost=("Shipping costs", "mean")
).round(2)

print(carrier_analysis.sort_values("Revenue", ascending=False))


# 8. Quality Analysis
print("\n--- QUALITY ANALYSIS ---")

quality_analysis = df.groupby("Inspection results").agg(
    Products=("SKU", "count"),
    Avg_Defect_Rate=("Defect rates", "mean"),
    Avg_Manufacturing_Cost=("Manufacturing costs", "mean"),
    Revenue=("Revenue generated", "sum")
).round(2)

print(quality_analysis)


# 9. Location Analysis
print("\n--- LOCATION ANALYSIS ---")

location_analysis = df.groupby("Location").agg(
    SKUs=("SKU", "nunique"),
    Products_Sold=("Number of products sold", "sum"),
    Revenue=("Revenue generated", "sum"),
    Avg_Shipping_Time=("Shipping times", "mean"),
    Avg_Shipping_Cost=("Shipping costs", "mean"),
    Avg_Defect_Rate=("Defect rates", "mean")
).round(2)

print(location_analysis.sort_values("Revenue", ascending=False))


# 10. Low Stock Products
print("\n--- LOW STOCK PRODUCTS ---")

low_stock = df[
    df["Stock levels"] <= 20
][
    ["SKU", "Product type", "Stock levels",
     "Number of products sold", "Revenue generated"]
].sort_values("Stock levels")

print(low_stock.to_string(index=False))


print("\n========== EDA COMPLETED ==========")