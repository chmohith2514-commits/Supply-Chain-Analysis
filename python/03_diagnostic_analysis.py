import pandas as pd

# Load data
file_path = "data/project_supply_chain_data.csv"

df = pd.read_csv(file_path, skiprows=4)

print("\n========== DIAGNOSTIC ANALYSIS ==========\n")

# 1. Revenue contribution
total_revenue = df["Revenue generated"].sum()

df["Revenue Contribution %"] = (
    df["Revenue generated"] / total_revenue * 100
)

print("1. TOP 10 REVENUE CONTRIBUTING SKUs")
print(
    df[["SKU", "Product type", "Revenue generated", "Revenue Contribution %"]]
    .sort_values("Revenue generated", ascending=False)
    .head(10)
    .to_string(index=False)
)

# 2. High Sales + Low Stock
print("\n2. HIGH SALES + LOW STOCK PRODUCTS")

high_sales_low_stock = df[
    (df["Number of products sold"] >= df["Number of products sold"].quantile(0.75)) &
    (df["Stock levels"] <= 20)
]

print(
    high_sales_low_stock[
        [
            "SKU",
            "Product type",
            "Number of products sold",
            "Stock levels",
            "Revenue generated",
            "Defect rates"
        ]
    ]
    .sort_values("Number of products sold", ascending=False)
    .to_string(index=False)
)

# 3. High Defect Products
print("\n3. TOP 10 HIGH DEFECT PRODUCTS")

print(
    df[
        ["SKU", "Product type", "Supplier name",
         "Defect rates", "Revenue generated", "Inspection results"]
    ]
    .sort_values("Defect rates", ascending=False)
    .head(10)
    .to_string(index=False)
)

# 4. Inspection Status
print("\n4. INSPECTION STATUS")

inspection = df["Inspection results"].value_counts()

print(inspection)

print("\nInspection Percentage:")
print((inspection / len(df) * 100).round(2))

# 5. Supplier Comparison
print("\n5. SUPPLIER PERFORMANCE")

supplier_analysis = df.groupby("Supplier name").agg(
    SKU_Count=("SKU", "count"),
    Avg_Defect_Rate=("Defect rates", "mean"),
    Avg_Lead_Time=("Lead time", "mean"),
    Avg_Manufacturing_Cost=("Manufacturing costs", "mean"),
    Avg_Shipping_Cost=("Shipping costs", "mean"),
    Total_Revenue=("Revenue generated", "sum")
).round(2)

print(
    supplier_analysis.sort_values(
        "Avg_Defect_Rate"
    ).to_string()
)

# 6. Route Cost Comparison
print("\n6. ROUTE COST COMPARISON")

route_analysis = df.groupby("Routes").agg(
    Shipment_Count=("SKU", "count"),
    Avg_Cost=("Costs", "mean"),
    Total_Cost=("Costs", "sum"),
    Avg_Shipping_Cost=("Shipping costs", "mean")
).round(2)

print(route_analysis.to_string())

# 7. Transportation Mode Analysis
print("\n7. TRANSPORTATION MODE ANALYSIS")

transport_analysis = df.groupby("Transportation modes").agg(
    Shipment_Count=("SKU", "count"),
    Avg_Cost=("Costs", "mean"),
    Avg_Shipping_Time=("Shipping times", "mean"),
    Avg_Shipping_Cost=("Shipping costs", "mean")
).round(2)

print(transport_analysis.to_string())

# 8. Location Quality Analysis
print("\n8. LOCATION QUALITY ANALYSIS")

location_analysis = df.groupby("Location").agg(
    SKU_Count=("SKU", "count"),
    Avg_Defect_Rate=("Defect rates", "mean"),
    Total_Revenue=("Revenue generated", "sum"),
    Avg_Manufacturing_Cost=("Manufacturing costs", "mean")
).round(2)

print(
    location_analysis.sort_values(
        "Avg_Defect_Rate",
        ascending=False
    ).to_string()
)

# 9. Lead Time Analysis
print("\n9. LEAD TIME ANALYSIS")

lead_time_analysis = df.groupby("Supplier name").agg(
    Avg_Supplier_Lead_Time=("Lead time", "mean"),
    Avg_Manufacturing_Lead_Time=("Manufacturing lead time", "mean"),
    Avg_Shipping_Time=("Shipping times", "mean")
).round(2)

print(
    lead_time_analysis.sort_values(
        "Avg_Supplier_Lead_Time",
        ascending=False
    ).to_string()
)

# 10. Manufacturing Cost vs Revenue
print("\n10. MANUFACTURING COST VS REVENUE")

df["Manufacturing Cost Ratio %"] = (
    df["Manufacturing costs"] /
    df["Revenue generated"] * 100
)

print(
    df[
        [
            "SKU",
            "Product type",
            "Revenue generated",
            "Manufacturing costs",
            "Manufacturing Cost Ratio %"
        ]
    ]
    .sort_values("Manufacturing Cost Ratio %", ascending=False)
    .head(10)
    .to_string(index=False)
)

# 11. Revenue Validation
print("\n11. REVENUE DATA VALIDATION")

df["Calculated Revenue"] = (
    df["Price"] * df["Number of products sold"]
)

df["Revenue Difference"] = (
    df["Revenue generated"] - df["Calculated Revenue"]
)

print(
    df[
        [
            "SKU",
            "Price",
            "Number of products sold",
            "Revenue generated",
            "Calculated Revenue",
            "Revenue Difference"
        ]
    ]
    .head(10)
    .to_string(index=False)
)

difference_count = (
    df["Revenue Difference"].abs() > 0.01
).sum()

print(
    f"\nRows where Revenue generated differs from Price × Products Sold: "
    f"{difference_count} out of {len(df)}"
)

print("\n========== ANALYSIS COMPLETED ==========\n")