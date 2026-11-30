import pandas as pd
df=pd.read_csv('data/messy_sales.csv')

#exercise 1
df.info()
print(df.isnull().sum())
#1: unit price should be a float, 2: order date should be a datetime, 3: order id should be a string, 4: customer id should be a datetime, 3: order id and order date have missing values

#excercise 2
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print(df.columns.tolist())

#excercise 3
print(df.shape)
df = df.dropna(subset=['order_id', 'order_date']).copy()

df['unit_price'] = (df['unit_price'].astype(str)
                    .str.replace('$', '', regex=False)
                    .str.replace(',', '', regex=False)
                    .astype(float))
df['quantity_sold'] = df['quantity_sold'].astype(float)

df['unit_price'] = df['unit_price'].fillna(df['unit_price'].mean())

qty_mean = df.loc[df['quantity_sold'] != 9999, 'quantity_sold'].mean()
df['quantity_sold'] = df['quantity_sold'].fillna(round(qty_mean))

print(df.shape)
print(df.isnull().sum())

#excercise 4
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print(df['order_date'].isna().sum())
df['quantity_sold'] = df['quantity_sold'].astype(int)
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)
print(df.dtypes)

#excercise 5
print(df.duplicated().sum())
df = df.drop_duplicates()
print(df.shape)

#excercise 6
print(df.describe())
# Suspicious 1 and likely business reason: unit price is negative, but this is likely a discount or refund, so we keep it
# Suspicious 2 and likely business reason: 9999 is a typed placeholder, not a real order

df = df[df['quantity_sold'] != 9999]

print(df.describe())

#excercise 7
df.to_csv('data/clean_sales.csv', index=False)
pd.read_csv('data/clean_sales.csv').info()
pd.read_csv('data/clean_sales.csv', parse_dates=['order_date']).info()