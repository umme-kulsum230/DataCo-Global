import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(
    r"D:\Data Analytics project\working data\DataCo_working.csv",
    encoding="latin1"
)

print("First 5 rows:")
print(df.head())

print("Dataset shape:")
print(df.shape)

print("Column names:")
print(df.columns)

print("Dataset information:")
df.info()

print("Statistical summary:")
print(df.describe())

print("Missing values:")
print(df.isnull().sum())

print("Duplicate rows:")
print(df.duplicated().sum())


df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace(r"[^a-z0-9_]", "", regex=True)
)

print(df.columns)

print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

# Remove customer email and password columns
df.drop(columns=["customer_email", "customer_password"], inplace=True)

print("Shape after removing duplicates:")
print(df.shape)

duplicate_columns = []

for col in range(len(df.columns)):
    for previous_col in range(col):
        if df.iloc[:, col].equals(df.iloc[:, previous_col]):
            duplicate_columns.append(df.columns[col])
            break

print("Duplicate columns:")
print(duplicate_columns)

print("Total duplicate columns:", len(duplicate_columns))

for col in range(len(df.columns)):
    for previous_col in range(col):
        if df.iloc[:, col].equals(df.iloc[:, previous_col]):
            print(
                df.columns[previous_col],
                "<-->",
                df.columns[col]
            )

print(df.isnull().sum())

missing_percentage = (
    df.isnull().sum() / len(df)
) * 100

print(missing_percentage)


numerical_columns = df.select_dtypes(
    include=np.number
).columns

categorical_columns = df.select_dtypes(
    include=["object", "category", "bool"]
).columns

for col in categorical_columns:
    df[col] = df[col].fillna("Unknown")

numeric_for_fill = [
    col for col in numerical_columns
    if not any(word in col.lower()
               for word in ["id", "zip", "postal", "latitude",
                            "longitude", "code"])
]

for col in numeric_for_fill:
    df[col] = df[col].fillna(df[col].median())


print("Missing values after treatment:")
print(df.isnull().sum())

print(df[numeric_for_fill].mean())

print(df[numeric_for_fill].median())


print(df[numeric_for_fill].mode().iloc[0])

print(
    df[numeric_for_fill].max()
    - df[numeric_for_fill].min()
)

print(df[numeric_for_fill].var())

print(df[numeric_for_fill].std())

print(df[numeric_for_fill].skew())

print(df[numeric_for_fill].describe())


correlation = df[numeric_for_fill].corr()

print(correlation)

plt.figure(figsize=(14, 10))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")
plt.show()

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="sales",
    y="order_profit_per_order"
)

plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.show()


for col in numeric_for_fill:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower) |
        (df[col] > upper)
    ]

    print(col, "Outliers:", len(outliers))
    
plt.figure(figsize=(10, 5))

sns.boxplot(x=df["sales"])

plt.title("Boxplot of Sales")
plt.xlabel("Sales")

plt.show()   
    
for col in numeric_for_fill:

    lower_cap = df[col].quantile(0.01)
    upper_cap = df[col].quantile(0.99)

    df[col] = df[col].clip(
        lower=lower_cap,
        upper=upper_cap
    )

print("Winsorization completed.")
    
    
kurtosis_value = df["sales"].kurt()

print("Kurtosis:", kurtosis_value)
    
plt.figure(figsize=(8, 5))

sns.kdeplot(
    data=df,
    x="sales",
    fill=True
)

plt.xlabel("Sales")
plt.ylabel("Density")
plt.title("Density Plot of Sales")

plt.show()

kurtosis_value = df["sales"].kurt()

print("Kurtosis:", kurtosis_value)

if kurtosis_value > 0:
    print("Leptokurtic")

elif kurtosis_value < 0:
    print("Platykurtic")

else:
    print("Mesokurtic")

plt.figure(figsize=(8, 5))

sns.kdeplot(
    data=df,
    x="sales",
    fill=True
)

plt.title(
    "Sales Density Plot - Kurtosis: "
    + str(round(kurtosis_value, 2))
)

plt.xlabel("Sales")
plt.ylabel("Density")

plt.show()

print(df["shipping_date_dateorders"].head(10).to_string(index=False))
    
print(df["order_date_dateorders"].head(10).to_string(index=False))   
    
print(df[["shipping_date_dateorders", "order_date_dateorders"]].dtypes)

df["shipping_date_dateorders"] = df["shipping_date_dateorders"].astype(str).str.strip()

df["order_date_dateorders"] = df["order_date_dateorders"].astype(str).str.strip()

print(df["shipping_date_dateorders"].head(10).to_string(index=False))   

print(df["shipping_date_dateorders"].value_counts().head(15))    

print(df["shipping_date_dateorders"].head(30).to_string(index=False))

print(df.loc[0, [
    "order_date_dateorders",
    "shipping_date_dateorders",
    "days_for_shipping_real",
    "days_for_shipment_scheduled"
]])
    
    
print(df.loc[0, [
    "order_date_dateorders",
    "shipping_date_dateorders",
    "days_for_shipping_real",
    "days_for_shipment_scheduled"
]])

print(df.loc[0, [
    "order_date_dateorders",
    "shipping_date_dateorders",
    "days_for_shipping_real",
    "days_for_shipment_scheduled"
]])

df["shipping_date_dateorders"] = pd.to_datetime(
    df["shipping_date_dateorders"],
    format="mixed",
    errors="coerce"
)

df["order_date_dateorders"] = pd.to_datetime(
    df["order_date_dateorders"],
    format="mixed",
    errors="coerce"
)

print(df[["shipping_date_dateorders", "order_date_dateorders"]].dtypes)

print("Missing shipping dates:",
      df["shipping_date_dateorders"].isna().sum())

print("Missing order dates:",
      df["order_date_dateorders"].isna().sum())

print(df[["shipping_date_dateorders", "order_date_dateorders"]].head())

missing_values = df.isnull().sum()

print(missing_values[missing_values > 0].sort_values(ascending=False))

missing_percentage = (df.isnull().sum() / len(df)) * 100

print(missing_percentage[missing_percentage > 0].sort_values(ascending=False))

df.to_csv(
    r"D:\Data Analytics project\final data\DataCo_Cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")

# ==========================================
# STEP 10: CREATE SEPARATE TABLES
# ==========================================
import pandas as pd

df = pd.read_csv(
    r"D:\Data Analytics project\final data\DataCo_Cleaned.csv",
    encoding="latin1"
)

print(df.shape)
print(df.columns.tolist())

customer_table = df[
    [col for col in customer_columns if col in df.columns]
].drop_duplicates(subset=["customer_id"]).copy()


import os

# Folder where separate tables will be saved
output_folder = r"D:\Data Analytics project\final data\separate_tables"

os.makedirs(output_folder, exist_ok=True)


# 1. CUSTOMER TABLE

customer_columns = [
    "customer_id",
    "customer_fname",
    "customer_lname",
    "customer_segment",
    "customer_street",
    "customer_city",
    "customer_state",
    "customer_country",
    "customer_zipcode"
]

customer_table = df[
    [col for col in customer_columns if col in df.columns]
].drop_duplicates(subset=["customer_id"]).copy()


# 2. PRODUCT TABLE

product_columns = [
    "product_card_id",
    "product_name",
    "product_category_id",
    "category_name",
    "product_price",
    "product_description"
]

product_table = df[
    [col for col in product_columns if col in df.columns]
].drop_duplicates(subset=["product_card_id"]).copy()


# 3. CATEGORY TABLE

category_columns = [
    "product_category_id",
    "category_name"
]

categories_table = df[
    [col for col in category_columns if col in df.columns]
].drop_duplicates().copy()


# 4. ORDERS TABLE

order_columns = [
    "order_id",
    "order_customer_id",
    "order_date_dateorders",
    "order_status",
    "order_city",
    "order_state",
    "order_country",
    "order_region",
    "order_zipcode",
    "market",
    "type",
    "shipping_date_dateorders",
    "shipping_mode",
    "days_for_shipping_real",
    "days_for_shipment_scheduled",
    "delivery_status",
    "late_delivery_risk"
]

orders_table = df[
    [col for col in order_columns if col in df.columns]
].drop_duplicates(subset=["order_id"]).copy()


# 5. ORDER ITEMS TABLE

order_item_columns = [
    "order_item_id",
    "order_item_order_id",
    "order_item_cardprod_id",
    "order_item_quantity",
    "order_item_discount",
    "order_item_discount_rate",
    "order_item_product_price",
    "order_item_total",
    "order_profit_per_order",
    "benefit_per_order",
    "sales",
    "sales_per_customer"
]

order_items_table = df[
    [col for col in order_item_columns if col in df.columns]
].drop_duplicates(subset=["order_item_id"]).copy()


# ==========================================
# STEP 11: SAVE EACH TABLE AS A CSV FILE
# ==========================================

customer_table.to_csv(
    os.path.join(output_folder, "Customers.csv"), index=False
)

product_table.to_csv(
    os.path.join(output_folder, "Products.csv"), index=False
)

categories_table.to_csv(
    os.path.join(output_folder, "Categories.csv"), index=False
)

orders_table.to_csv(
    os.path.join(output_folder, "Orders.csv"), index=False
)

order_items_table.to_csv(
    os.path.join(output_folder, "Order_Items.csv"), index=False
)


# ==========================================
# STEP 12: CHECK THE TABLES
# ==========================================

print("CUSTOMER TABLE:", customer_table.shape)
print("PRODUCT TABLE:", product_table.shape)
print("CATEGORY TABLE:", categories_table.shape)
print("ORDERS TABLE:", orders_table.shape)
print("ORDER ITEMS TABLE:", order_items_table.shape)

print("All separate tables have been saved successfully!")


import pandas as pd

df_check = pd.read_csv(
    r"D:\Data Analytics project\final data\DataCo_Cleaned.csv",
    encoding="latin1"
)

print(df_check.shape)


pip install sqlalchemy pymysql



import pandas as pd
import matplotlib.pyplot as plt
import os

# ---------------------------------------
# Load the cleaned dataset
# ---------------------------------------

file_path = r"D:\Data Analytics project\final data\DataCo_Cleaned.csv"

df = pd.read_csv(file_path, encoding="latin1")

# Create a folder to save all charts
output_folder = r"D:\Data Analytics project\Chapter 8 Charts"
os.makedirs(output_folder, exist_ok=True)

# Convert required columns
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")
df["order_date_dateorders"] = pd.to_datetime(
    df["order_date_dateorders"],
    dayfirst=True,
    errors="coerce"
)

print("Dataset loaded successfully!")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])


# =======================================
# 8.5 PRODUCT ANALYSIS
# =======================================

product_sales = (
    df.groupby("category_name")["sales"]
    .sum()
    .nlargest(10)
)

plt.figure(figsize=(10, 6))
product_sales.plot(kind="bar")

plt.title("Top 10 Product Categories by Total Sales")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=35)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Figure_8.5.1_Product_Analysis.png"),
    dpi=300
)
plt.show()


# =======================================
# 8.6 CUSTOMER ANALYSIS
# =======================================

customer_sales = (
    df.groupby("customer_id")["sales"]
    .sum()
    .nlargest(10)
)

plt.figure(figsize=(10, 6))
customer_sales.plot(kind="bar")

plt.title("Top 10 Customers by Total Sales")
plt.xlabel("Customer ID")
plt.ylabel("Total Sales")
plt.xticks(rotation=35)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Figure_8.6.1_Customer_Analysis.png"),
    dpi=300
)
plt.show()


# =======================================
# 8.7 ORDER ANALYSIS
# =======================================

df["month"] = (
    df["order_date_dateorders"]
    .dt.to_period("M")
    .dt.to_timestamp()
)

monthly_orders = (
    df.dropna(subset=["month", "order_id"])
    .groupby("month")["order_id"]
    .nunique()
    .sort_index()
)

plt.figure(figsize=(11, 6))
monthly_orders.plot(kind="line", marker="o")

plt.title("Monthly Number of Distinct Orders")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Figure_8.7.1_Order_Analysis.png"),
    dpi=300
)
plt.show()


# =======================================
# 8.8 REGIONAL ANALYSIS
# =======================================

regional_sales = (
    df.groupby("order_region")["sales"]
    .sum()
    .nlargest(10)
)

plt.figure(figsize=(10, 6))
regional_sales.plot(kind="bar")

plt.title("Top 10 Regions by Total Sales")
plt.xlabel("Order Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=35)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Figure_8.8.1_Regional_Analysis.png"),
    dpi=300
)
plt.show()


# =======================================
# 8.9 SALES ANALYSIS
# =======================================

monthly_sales = (
    df.dropna(subset=["month", "sales"])
    .groupby("month")["sales"]
    .sum()
    .sort_index()
)

plt.figure(figsize=(11, 6))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Total Sales")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Figure_8.9.1_Sales_Analysis.png"),
    dpi=300
)
plt.show()


# =======================================
# 8.10 DELIVERY ANALYSIS
# =======================================

delivery_counts = df["delivery_status"].value_counts()

plt.figure(figsize=(10, 6))
delivery_counts.plot(kind="bar")

plt.title("Delivery Status Distribution")
plt.xlabel("Delivery Status")
plt.ylabel("Number of Dataset Records")
plt.xticks(rotation=35)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "Figure_8.10.1_Delivery_Analysis.png"),
    dpi=300
)
plt.show()


# =======================================
# COMPLETION MESSAGE
# =======================================

print("\nAll six charts generated successfully!")
print("Charts saved inside:", output_folder)



import pandas as pd

# Load cleaned dataset
file_path = r"D:\Data Analytics project\final data\DataCo_Cleaned.csv"
df = pd.read_csv(file_path, encoding="latin1")

# Select numerical variables
columns = [
    "sales",
    "benefit_per_order",
    "order_item_quantity",
    "days_for_shipping_real",
    "order_item_discount"
]

# Calculate statistical measures
results = []

for col in columns:
    data = pd.to_numeric(df[col], errors="coerce").dropna()

    results.append({
        "Variable": col,
        "Mean": round(data.mean(), 2),
        "Median": round(data.median(), 2),
        "Mode": round(data.mode().iloc[0], 2),
        "Standard Deviation": round(data.std(), 2),
        "Range": round(data.max() - data.min(), 2)
    })

# Display final table
statistics_table = pd.DataFrame(results)

print("\nMEASURES OF CENTRAL TENDENCY AND DISPERSION")
print(statistics_table.to_string(index=False))

# Save results
statistics_table.to_csv(
    r"D:\Data Analytics project\Section_9.2_Statistics.csv",
    index=False
)

print("\nStatistics calculated and saved successfully!")


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# LOAD DATASET
# ==========================================

file_path = r"D:\Data Analytics project\final data\DataCo_Cleaned.csv"

df = pd.read_csv(file_path, encoding="latin1")

output_folder = r"D:\Data Analytics project\Chapter 9 Statistics"
os.makedirs(output_folder, exist_ok=True)

# Five numerical variables used in Section 9.2
columns = [
    "sales",
    "benefit_per_order",
    "order_item_quantity",
    "days_for_shipping_real",
    "order_item_discount"
]

data = df[columns].apply(pd.to_numeric, errors="coerce")

print("Dataset loaded successfully!")


# ==========================================
# 9.3 SKEWNESS AND KURTOSIS
# ==========================================

skew_kurtosis = pd.DataFrame({
    "Variable": columns,
    "Skewness": [data[c].skew() for c in columns],
    "Kurtosis": [data[c].kurt() for c in columns]
})

print("\n9.3 SKEWNESS AND KURTOSIS")
print(skew_kurtosis.round(3).to_string(index=False))

skew_kurtosis.to_csv(
    os.path.join(output_folder, "9.3_Skewness_Kurtosis.csv"),
    index=False
)

# Density plots
for col in columns:
    plt.figure(figsize=(9, 5))
    sns.kdeplot(data=data[col].dropna(), fill=True)

    plt.title("Density Plot of " + col)
    plt.xlabel(col)
    plt.ylabel("Density")
    plt.tight_layout()

    plt.savefig(
        os.path.join(output_folder, "Density_" + col + ".png"),
        dpi=300
    )
    plt.show()


# ==========================================
# 9.4 IQR ANALYSIS
# ==========================================

iqr_results = []

for col in columns:
    values = data[col].dropna()

    Q1 = values.quantile(0.25)
    Q3 = values.quantile(0.75)
    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = ((values < lower_limit) | (values > upper_limit)).sum()

    iqr_results.append({
        "Variable": col,
        "Q1": round(Q1, 2),
        "Q3": round(Q3, 2),
        "IQR": round(IQR, 2),
        "Lower Limit": round(lower_limit, 2),
        "Upper Limit": round(upper_limit, 2),
        "Potential Outliers": int(outliers)
    })

iqr_table = pd.DataFrame(iqr_results)

print("\n9.4 IQR ANALYSIS")
print(iqr_table.to_string(index=False))

iqr_table.to_csv(
    os.path.join(output_folder, "9.4_IQR_Analysis.csv"),
    index=False
)


# ==========================================
# 9.5 BOX PLOT ANALYSIS
# ==========================================

for col in columns:
    plt.figure(figsize=(9, 5))
    sns.boxplot(x=data[col])

    plt.title("Box Plot of " + col)
    plt.xlabel(col)
    plt.tight_layout()

    plt.savefig(
        os.path.join(output_folder, "Boxplot_" + col + ".png"),
        dpi=300
    )
    plt.show()


# ==========================================
# 9.6 CORRELATION ANALYSIS
# ==========================================

correlation_matrix = data.corr()

print("\n9.6 CORRELATION MATRIX")
print(correlation_matrix.round(3))

correlation_matrix.to_csv(
    os.path.join(output_folder, "9.6_Correlation_Matrix.csv")
)

plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "9.6_Correlation_Heatmap.png"),
    dpi=300
)
plt.show()


# ==========================================
# 9.7 COVARIANCE ANALYSIS
# ==========================================

covariance_matrix = data.cov()

print("\n9.7 COVARIANCE MATRIX")
print(covariance_matrix.round(3))

covariance_matrix.to_csv(
    os.path.join(output_folder, "9.7_Covariance_Matrix.csv")
)


# ==========================================
# 9.8 SUMMARY OF STATISTICAL RESULTS
# ==========================================

summary = pd.DataFrame({
    "Variable": columns,
    "Mean": data.mean().values,
    "Median": data.median().values,
    "Standard Deviation": data.std().values,
    "Skewness": data.skew().values,
    "Kurtosis": data.kurt().values
})

summary = summary.round(3)

print("\n9.8 SUMMARY OF STATISTICAL RESULTS")
print(summary.to_string(index=False))

summary.to_csv(
    os.path.join(output_folder, "9.8_Statistical_Summary.csv"),
    index=False
)

print("\nALL STATISTICAL ANALYSIS COMPLETED!")
print("All tables and plots saved in:")
print(output_folder)


pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

print("\nFULL CORRELATION MATRIX")
print(correlation_matrix.round(3))

print("\nFULL COVARIANCE MATRIX")
print(covariance_matrix.round(3))





