# Exercise 1
import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())

# The first issue is that customer ID has 362 missing values. Region also has 111 missing values. Lastly, unit price is stored as a string when it should be a float. 

# Exercise 2

df.columns = df.columns.str.lower().str.replace(" ","_")
print(df.columns)

# Exercise 3

# Show the shape of the data before cleaning it, should be at 4800
print("Shape before cleaning:", df.shape)

# The quantity sold set had only a few missing values, and the mean of this can be computed because it uses floats. 
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Drop rows with missing order_date and order_id
df = df.dropna(subset=["order_id", "order_date"])

# Show the shape of the data after cleaning it
print("Shape after cleaning:", df.shape)

# Exercise 4

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
nat_count = df["order_date"].isna().sum()
print("Dates converted to NaT:", nat_count)

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)
df["quantity_sold"].astype(int)
print(df.dtypes)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

# Exercise 5

print("Number of duplicated rows:", df.duplicated().sum())

df.drop_duplicates(inplace=True)
print("Number of duplicated rows after dropping:", df.duplicated().sum())
print("Shape after dropping duplicates:", df.shape)

# Exercise 6

print(df.describe())
# One statistic that looks suspicious in this data is that the minimum shows to negative values for unit price and revenue. A business solution for this could be that these negative values are returns. Another odd statistic is that the maximum is 9999, which is a very large number. The max is very far apart from the other values. A business soltuion for this could be that someone typed this value incorrectly. 

df = df[df["quantity_sold"] != 9999]
print("Shape after removing 9999 values:", df.shape)
# I dropped these rows because they contained the suspicious 9999 values in the quantity_sold column.

# Exercise 7

df.to_csv("data/clean_sales.csv", index=False)
print("Cleaned data saved to data/clean_sales.csv")

clean_df = pd.read_csv("data/clean_sales.csv")
print(clean_df.info())

clean_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(clean_df.info())
