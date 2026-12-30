import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("data/Superstore_Cleaned.csv")

# Connect to SQLite database
conn = sqlite3.connect("shop.db")

# Create sales table
df.to_sql("sales", conn, if_exists="replace", index=False)

# Verify database
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM sales")

print("Total records loaded:", cursor.fetchone()[0])

conn.close()

print("Database loading completed successfully!")