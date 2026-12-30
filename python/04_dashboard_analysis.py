import pandas as pd

# Load dataset
file_path = "data/project_supply_chain_data.csv"
df = pd.read_csv(file_path, skiprows=4)

print("\n========== DASHBOARD ANALYSIS ==========\n")

# -----------------------------
# 1. OVERALL KPIs
# -----------------------------

print("1. OVERALL KPIs")

total_revenue = df["Revenue generated"].sum()
total_products_sold = df["Number of products sold"].sum()
avg_defect_rate = df["Defect rates"].mean()
avg_lead_time = df["Lead time"].mean()
avg_shipping_time = df["Shipping times"].mean()
total_shipping_cost = df["Shipping costs"].sum()
total_manufacturing_cost = df["Manufacturing costs"].sum()
total_operational_cost = df["Costs"].sum()

print(f"Total Revenue: {total_revenue:,.2f}")
print(f"Total Products Sold: {total_products_sold:,}")
print(f"Average Defect Rate: {avg_defect_rate:.2f}%")
print(f"Average Supplier Lead Time: {avg_lead_time:.2f} days")
print(f"Average Shipping Time: {avg_shipping_time:.2f} days")
print(f"Total Shipping Cost: {total_shipping_cost:,.2f}")
print(f"Total Manufacturing Cost: {total_manufacturing_cost:,.2f}")
print(f"Total Operational Cost: {total_operational_cost:,.2f}")


# -----------------------------
# 2. PRODUCT TYPE COMPARISON
# -----------------------------

print("\n2. PRODUCT TYPE COMPARISON")

product_analysis = df.groupby("Product type").agg(
    SKU_Count=("SKU", "count"),
    Total_Revenue=("Revenue generated", "sum"),
    Products_Sold=("Number of products sold", "sum"),
    Avg_Stock=("Stock levels", "mean"),
    Avg_Defect_Rate=("Defect rates", "mean"),
    Avg_Lead_Time=("Lead time", "mean"),
    Avg_Shipping_Time=("Shipping times", "mean"),
    Avg_Manufacturing_Cost=("Manufacturing costs", "mean")
).round(2)

print(product_analysis.to_string())


# -----------------------------
# 3. SUPPLIER COMPARISON
# -----------------------------

print("\n3. SUPPLIER COMPARISON")

supplier_analysis = df.groupby("Supplier name").agg(
    SKU_Count=("SKU", "count"),
    Total_Revenue=("Revenue generated", "sum"),
    Avg_Defect_Rate=("Defect rates", "mean"),
    Avg_Lead_Time=("Lead time", "mean"),
    Avg_Manufacturing_Lead_Time=("Manufacturing lead time", "mean"),
    Avg_Shipping_Time=("Shipping times", "mean"),
    Avg_Manufacturing_Cost=("Manufacturing costs", "mean")
).round(2)

print(supplier_analysis.to_string())


# -----------------------------
# 4. INVENTORY RISK
# -----------------------------

print("\n4. INVENTORY RISK")

low_stock = df[df["Stock levels"] <= 20]

print(f"SKUs with Stock <= 20: {len(low_stock)}")
print(
    low_stock[
        [
            "SKU",
            "Product type",
            "Number of products sold",
            "Stock levels",
            "Revenue generated"
        ]
    ]
    .sort_values("Number of products sold", ascending=False)
    .head(10)
    .to_string(index=False)
)


# -----------------------------
# 5. QUALITY / INSPECTION
# -----------------------------

print("\n5. QUALITY / INSPECTION ANALYSIS")

quality_analysis = df.groupby("Inspection results").agg(
    SKU_Count=("SKU", "count"),
    Avg_Defect_Rate=("Defect rates", "mean"),
    Total_Revenue=("Revenue generated", "sum")
).round(2)

quality_analysis["Percentage_of_SKUs"] = (
    quality_analysis["SKU_Count"] / len(df) * 100
).round(2)

print(quality_analysis.to_string())


# -----------------------------
# 6. TRANSPORTATION COMPARISON
# -----------------------------

print("\n6. TRANSPORTATION COMPARISON")

transport_analysis = df.groupby("Transportation modes").agg(
    Shipment_Count=("SKU", "count"),
    Avg_Cost=("Costs", "mean"),
    Avg_Shipping_Cost=("Shipping costs", "mean"),
    Avg_Shipping_Time=("Shipping times", "mean"),
    Total_Revenue=("Revenue generated", "sum")
).round(2)

print(transport_analysis.to_string())


# -----------------------------
# 7. ROUTE COMPARISON
# -----------------------------

print("\n7. ROUTE COMPARISON")

route_analysis = df.groupby("Routes").agg(
    Shipment_Count=("SKU", "count"),
    Avg_Cost=("Costs", "mean"),
    Total_Cost=("Costs", "sum"),
    Avg_Shipping_Time=("Shipping times", "mean")
).round(2)

print(route_analysis.to_string())


# -----------------------------
# 8. LOCATION COMPARISON
# -----------------------------

print("\n8. LOCATION COMPARISON")

location_analysis = df.groupby("Location").agg(
    SKU_Count=("SKU", "count"),
    Total_Revenue=("Revenue generated", "sum"),
    Avg_Defect_Rate=("Defect rates", "mean"),
    Avg_Manufacturing_Cost=("Manufacturing costs", "mean"),
    Avg_Lead_Time=("Lead time", "mean")
).round(2)

print(location_analysis.to_string())


# -----------------------------
# 9. CARRIER COMPARISON
# -----------------------------

print("\n9. SHIPPING CARRIER COMPARISON")

carrier_analysis = df.groupby("Shipping carriers").agg(
    Shipment_Count=("SKU", "count"),
    Avg_Shipping_Cost=("Shipping costs", "mean"),
    Avg_Shipping_Time=("Shipping times", "mean"),
    Total_Revenue=("Revenue generated", "sum")
).round(2)

print(carrier_analysis.to_string())


# -----------------------------
# 10. TOP PRODUCTS
# -----------------------------

print("\n10. TOP 10 PRODUCTS BY REVENUE")

top_products = df[
    [
        "SKU",
        "Product type",
        "Revenue generated",
        "Number of products sold",
        "Stock levels",
        "Defect rates"
    ]
].sort_values(
    "Revenue generated",
    ascending=False
).head(10)

print(top_products.to_string(index=False))


# -----------------------------
# 11. BOTTLENECK SUMMARY
# -----------------------------

print("\n11. BOTTLENECK SUMMARY")

pending_count = (df["Inspection results"] == "Pending").sum()
fail_count = (df["Inspection results"] == "Fail").sum()
low_stock_count = (df["Stock levels"] <= 20).sum()

highest_defect_supplier = (
    df.groupby("Supplier name")["Defect rates"]
    .mean()
    .idxmax()
)

highest_defect_location = (
    df.groupby("Location")["Defect rates"]
    .mean()
    .idxmax()
)

highest_cost_route = (
    df.groupby("Routes")["Costs"]
    .mean()
    .idxmax()
)

longest_lead_supplier = (
    df.groupby("Supplier name")["Lead time"]
    .mean()
    .idxmax()
)

print(f"Pending inspections: {pending_count}% of records")
print(f"Failed inspections: {fail_count}% of records")
print(f"Low-stock SKUs: {low_stock_count}")
print(f"Highest defect supplier: {highest_defect_supplier}")
print(f"Highest defect location: {highest_defect_location}")
print(f"Highest average-cost route: {highest_cost_route}")
print(f"Longest average supplier lead time: {longest_lead_supplier}")


print("\n========== DASHBOARD ANALYSIS COMPLETED ==========\n")