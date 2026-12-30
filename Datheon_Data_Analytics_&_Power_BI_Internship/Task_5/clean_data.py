import pandas as pd

# Load the original dataset
df = pd.read_csv("data/Superstore.csv")

# Display basic information
print("DATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

print("\nDATA TYPES:")
print(df.dtypes)

print("\nFIRST FIVE RECORDS:")
print(df.head())

print("\nLAST 10 RECORDS:")
print(df.tail(10).to_string())

print("\nNUMBER OF COMPLETELY EMPTY ROWS:")
print(df.isnull().all(axis=1).sum())

print("\nUNIQUE ROW IDs:")
print(df["Row ID"].nunique())

print("\nDUPLICATE ROW ID COUNT:")
print(df["Row ID"].duplicated().sum())

print("\nROWS WITH MISSING SALES:")
print(df[df["Sales"].isnull()].head(10).to_string())



# Separate the suspected sales section
sales_data = df.iloc[:9994].copy()

print("\nSALES DATA SHAPE:")
print(sales_data.shape)

print("\nDUPLICATE ROWS IN SALES DATA:")
print(sales_data.duplicated().sum())

print("\nDUPLICATE ROW IDs IN SALES DATA:")
print(sales_data["Row ID"].duplicated().sum())

print("\nMISSING VALUES IN SALES DATA:")
print(sales_data.isnull().sum())

print("\nLAST FIVE SALES RECORDS:")
print(sales_data.tail())


# STEP 5: Remove the appended returns section
cleaned_df = df.iloc[:9994].copy()

# STEP 6: Convert date columns
cleaned_df["Order Date"] = pd.to_datetime(
    cleaned_df["Order Date"],
    format="%m/%d/%Y"
)

cleaned_df["Ship Date"] = pd.to_datetime(
    cleaned_df["Ship Date"],
    format="%m/%d/%Y"
)

# STEP 7: Correct numerical data types
cleaned_df["Row ID"] = cleaned_df["Row ID"].astype(int)
cleaned_df["Quantity"] = cleaned_df["Quantity"].astype(int)
cleaned_df["Postal Code"] = cleaned_df["Postal Code"].fillna(0).astype(int)

# STEP 8: Save cleaned dataset
cleaned_df.to_csv("data/Superstore_Cleaned.csv", index=False)

print("\nCLEANING COMPLETED!")
print("Cleaned dataset shape:", cleaned_df.shape)
print("Missing values:", cleaned_df.isnull().sum().sum())
print("Duplicate rows:", cleaned_df.duplicated().sum())
print("Saved as: data/Superstore_Cleaned.csv")

