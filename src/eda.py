import pandas as pd
df1 = pd.read_csv('data/cleaned_sales_data.csv')
# print(df1.head())
# print(df1.shape)
# print(df1.dtypes)
total_sales = df1['Sales'].sum()
total_profit=df1['Profit'].sum()
total_quantity=df1['Quantity'].sum()
total_orders = df1['Order ID'].nunique()
total_customers = df1['Customer ID'].nunique()
print(f"total sales : {total_sales:,.2f}\ntotal profit:{total_profit:,.2f}\ntotal quantity : {total_quantity}\ntotal_orders:{total_orders}\ntotal_customers:{total_customers}")
total_margin=(total_profit/total_sales)*100
print("total_margin:",total_margin,'%')
sales_cat = df1.groupby('Category')['Sales'].sum()
print(sales_cat)
category_profit=df1.groupby('Category')['Profit'].sum()
print(category_profit)
sorted_sales=sales_cat.sort_values(ascending=False)
sorted_profit=category_profit.sort_values(ascending=False)
print(sorted_sales)
print(sorted_profit)
category_summary = df1.groupby('Category').agg({
    'Sales':"sum",
    'Profit':"sum",
    'Quantity':"sum",
    'Discount':"mean"
})
category_summary=category_summary.reset_index()
category_summary.index = range(1, len(category_summary) + 1)
print(category_summary.round(2))
category_summary['Profit_margin'] = ((category_summary['Profit']/category_summary['Sales'])*100)
print(category_summary['Profit_margin'])
subcategory_summary=df1['Category']

subcategory_summary=df1.groupby('Sub-Category').agg({
    'Sales':'sum',
    'Profit':'sum',
    'Quantity':'sum',
    'Discount':'mean'
})
subcategory_summary=subcategory_summary.reset_index()
subcategory_summary=subcategory_summary.sort_values(by='Profit',ascending=True)
subcategory_summary.index=range(1,len(subcategory_summary)+1)
print(subcategory_summary.round(2))
loss_making_subcategories=subcategory_summary[subcategory_summary['Profit'] < 0]
print(loss_making_subcategories)
total_loss = loss_making_subcategories['Profit'].sum()
total_loss_sales = loss_making_subcategories['Sales'].sum()
loss_count=len(loss_making_subcategories)
loss_percentage=(loss_count/len(subcategory_summary))*100
print(f"Total loss : {total_loss:,.2f}\nTotal loss sales :{total_loss_sales:,.2f}\nLoss count:{loss_count}\nLoss percentage:{loss_percentage:,.2f}")
top_5_profitable = subcategory_summary.sort_values(by='Profit',ascending=False).head().round(2)
print(top_5_profitable[['Sub-Category','Profit']])
top_5_sales =subcategory_summary.sort_values(by='Sales',ascending=False).head()
print(top_5_sales[['Sub-Category','Sales','Profit']].round(2))

#dataframe


region_summary = df1.groupby('Region').agg({
    'Sales':'sum',
    'Profit':'sum',
    'Quantity':"sum",
    'Discount':'mean'
})
region_summary= region_summary.reset_index()
region_summary=region_summary.sort_values(by='Sales',ascending=False)
region_summary.index=range(1,len(region_summary)+1)

print(region_summary.round(2))
region_summary['Profit_margin']=(region_summary['Profit']/region_summary['Sales'])*100
region_summary['Sales_contribution']=(region_summary['Sales']/(region_summary['Sales'].sum()))*100
print(region_summary.round(2))


#dataframe
state_summary=df1.groupby('State').agg({
    'Sales':'sum',
    'Profit':'sum',
    "Quantity":'sum',
    'Discount':'mean'
})
state_summary=state_summary.reset_index()
state_summary['Profit_margin']=(state_summary['Profit']/state_summary['Sales'])*100
top_5_states=state_summary.sort_values(by='Sales',ascending=False).head()
loss_state=state_summary[state_summary['Profit'] < 0]
print("\nSTATE-WISE SUMMARY")
print(state_summary.round(2))

print("\nTOP 5 STATES BY SALES")
print(top_5_states.round(2))

print("\nLOSS-MAKING STATES")
print(loss_state.round(2))

#dataframe
customer_summary=df1.groupby('Customer ID').agg({
    'Sales':'sum',
    'Profit':'sum',
    "Quantity":'sum',
    "Order ID":'nunique'
})
customer_summary=customer_summary.reset_index()
top_5 = customer_summary.sort_values(by='Sales',ascending=False).head()
customer_summary=customer_summary.rename(columns={'Order ID':'Total_Orders'})
print(customer_summary.round(2))
print(top_5.round(2))
customer_summary['Average_order_value']=(customer_summary['Sales']/customer_summary['Total_Orders'])
customer_summary['Profit_margin']=(customer_summary['Profit']/customer_summary['Sales'])*100
print(customer_summary.round(2))


#dataframe
product_summary=df1.groupby(['Product ID','Product Name']).agg({
    'Sales':'sum',
    'Profit':'sum',
    'Quantity':'sum',
    'Discount':'mean'
})
product_summary=product_summary.reset_index()
product_summary['Profit_margin']=(product_summary['Profit']/product_summary['Sales'])*100
top_5_sales = product_summary.sort_values(by='Sales' , ascending=False).head()
top_5_profit=product_summary.sort_values(by='Profit' , ascending=False).head()
loss_products=product_summary[product_summary['Profit'] < 0]
print(f"{top_5_profit.round(2)}\n{top_5_sales.round(2)}\n{product_summary}\n{loss_products.round(2)}")

#dataframe
yearly_summary=df1.groupby('Order year').agg({
    'Sales':'sum',
    'Profit':'sum',
    'Quantity':'sum',
    'Order ID':'nunique'

})
yearly_summary=yearly_summary.reset_index()
yearly_summary=yearly_summary.rename(columns={'Order ID':'Total_Orders'})
yearly_summary['Profit_margin']=(yearly_summary['Profit']/yearly_summary['Sales'])*100
yearly_summary=yearly_summary.sort_values(by='Order year',ascending=True)
yearly_summary['Sales_growth']=yearly_summary['Sales'].pct_change()*100
yearly_summary['Profit_growth']=yearly_summary['Profit'].pct_change()*100
print(yearly_summary.round(2).to_string(index=False))


#dataframe
monthly_summary=df1.groupby(['Order year','Order month','Month name']).agg({
    'Sales':'sum',
    'Profit':'sum',
    'Quantity':'sum',
    'Order ID':'nunique'
})
monthly_summary=monthly_summary.reset_index()
monthly_summary=monthly_summary.rename(columns={'Order ID':'Total_Orders'})
monthly_summary['Profit_margin']=(monthly_summary['Profit']/monthly_summary['Sales'])*100
monthly_summary=monthly_summary.sort_values(by=['Order year','Order month'],ascending=True)
monthly_summary['Monthly_sales_growth']=monthly_summary['Sales'].pct_change()*100
print(monthly_summary.round(2).to_string(index=False))

#dataframe
discount_summary=df1.groupby('Discount').agg({
    'Sales':'sum',
    'Profit':'sum',
    'Quantity':'sum',
    'Order ID':'nunique'
})
discount_summary=discount_summary.reset_index()
discount_summary=discount_summary.rename(columns={'Order ID':'Total_Orders'})
discount_summary['Profit_margin']=(discount_summary['Profit']/discount_summary['Sales'])*100
discount_summary=discount_summary.sort_values(by='Discount',ascending=True)
print(discount_summary.round(2).to_string(index=False))
discount_profit_corr=df1['Discount'].corr(df1['Profit'])
discount_sales_corr	=df1['Discount'].corr(df1['Sales'])
sales_profit_corr=df1['Sales'].corr(df1['Profit'])
print(f"Discount-Profit correlation: {discount_profit_corr:.4f}")
print(f"Discount-Sales correlation: {discount_sales_corr:.4f}")
print(f"Sales-Profit correlation: {sales_profit_corr:.4f}")