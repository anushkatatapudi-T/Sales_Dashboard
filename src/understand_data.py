
import pandas as pd

# Load the sales dataset
df = pd.read_csv("data/sales_data.csv",encoding= 'latin1')

# # Display first five rows
# print("FIRST FIVE ROWS")
# print(df.head())

# # Dataset dimensions
# print("\nDATASET SHAPE")
# print(df.shape)

# # Column names
# print("\nCOLUMN NAMES")
# print(df.columns)

# # Data types
# print("\nDATA TYPES")
# print(df.dtypes)

# # Dataset information
# print("\nDATASET INFORMATION")
# df.info()

# #data cleaning
col_to_check = df.columns.drop('Row ID')
print(df[df.duplicated(subset=col_to_check,keep=False)])
cleaned_df= df.drop_duplicates(subset =col_to_check )
print(cleaned_df)

#datetime
cleaned_df['Order Date'] = pd.to_datetime(cleaned_df['Order Date'],format='%m/%d/%Y')
print(cleaned_df)
cleaned_df['Ship Date']=pd.to_datetime(cleaned_df['Ship Date'],format='%m/%d/%Y')
print(cleaned_df)
print(cleaned_df.dtypes)
cleaned_df['Order year'] = cleaned_df['Order Date'].dt.year
cleaned_df['Order month']=cleaned_df['Order Date'].dt.month
cleaned_df['Order Day']=cleaned_df['Order Date'].dt.day
cleaned_df['Month name']=cleaned_df['Order Date'].dt.month_name()
cleaned_df['Shipping days']=(cleaned_df['Ship Date']-cleaned_df['Order Date']).dt.days
print(cleaned_df)
print(cleaned_df.isnull().sum())
invalid_sales=cleaned_df['Sales'] <= 0
print(invalid_sales.sum())
invalid_quantity=cleaned_df['Quantity'] <= 0
print(invalid_quantity.sum())
invalid_discount=(cleaned_df['Discount'] < 0 )| (cleaned_df['Discount'] > 1)
print(invalid_discount.sum())
invalid_shipping = cleaned_df['Shipping days'] < 0
print(invalid_shipping.sum())
print(cleaned_df.shape)
print(cleaned_df.isnull().sum())
cleaned_df.to_csv("data/cleaned_sales_data.csv",index=False)
