import pandas as pd

file_path = "data/project_supply_chain_data.csv"

# Read both tables
supplier_df = pd.read_csv(file_path, nrows=3)
supply_chain_df = pd.read_csv(file_path, skiprows=4)

print("========== SUPPLIER PERFORMANCE ==========")

print("\nSupplier Names:")
print(supplier_df["Supplier_Name"].unique())

print("\nSupplier Performance Data:")
print(supplier_df)


print("\n========== SUPPLY CHAIN DATA ==========")

# Product types
print("\nProduct Types:")
print(supply_chain_df["Product type"].value_counts())

# Suppliers
print("\nSuppliers:")
print(supply_chain_df["Supplier name"].value_counts())

# Customer demographics
print("\nCustomer Demographics:")
print(supply_chain_df["Customer demographics"].value_counts())

# Shipping carriers
print("\nShipping Carriers:")
print(supply_chain_df["Shipping carriers"].value_counts())

# Transportation modes
print("\nTransportation Modes:")
print(supply_chain_df["Transportation modes"].value_counts())

# Routes
print("\nRoutes:")
print(supply_chain_df["Routes"].value_counts())

# Locations
print("\nLocations:")
print(supply_chain_df["Location"].value_counts())

# Inspection results
print("\nInspection Results:")
print(supply_chain_df["Inspection results"].value_counts())

# Availability
print("\nAvailability:")
print(supply_chain_df["Availability"].value_counts())

# Numeric summary
print("\n========== NUMERIC SUMMARY ==========")
print(supply_chain_df.describe().T)