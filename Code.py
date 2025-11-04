import pandas as pd
df=pd.read_csv("Sales data.csv")
print("Before Cleaning:")
print(df.head())
print(df.info())
# 3. Remove duplicate rows
df = df.drop_duplicates()
# 4. Handle missing values:
# Numerical → Fill with median
# Text → Fill with mode (most frequent value)
for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].fillna(df[col].mode()[0])
    else:
        df[col] = df[col].fillna(df[col].median())
if 'CusNamee' in df.columns:
    df['CusName'] = df['CusName'].str.title().str.strip()
# 6. Convert date column to date format (if exists)
if 'OrderDate' in df.columns:
    df['OrderDate'] = pd.to_datetime(df['OrderDate'], errors='coerce')
# 7. Recalculate Total_Amount (if Quantity & Price exist)
if set(['Quan', 'PriceItem']).issubset(df.columns):
    df['TotalAmount'] = df['Quan'] * df['PriceItem']
df.columns = df.columns.str.lower().str.replace(" ", "_")

# 9. Save cleaned dataset
df.to_csv("Sales_Cleaned_Pandas.csv", index=False)

print("✅ Cleaning Complete!")
print("💾 File saved as: Sales_Cleaned_Pandas.csv\n")

# 10. Show cleaned sample
print("After Cleaning:")
print(df.head())