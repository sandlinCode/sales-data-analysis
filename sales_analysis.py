import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

import os

os.makedirs(r"C:\Users\ALKARAM Computers\Desktop\data Analysis\5_outputs\charts", exist_ok=True)
df=pd.read_csv(r"C:\Users\ALKARAM Computers\Desktop\data Analysis\mydataset\raw_data.csv")
#show
#print(df.head())
#checking missing values
#print(df.isnull().sum())
#portal code
df['Postal Code'] = df['Postal Code'].fillna(0)
#conversion of data
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)

# Create new columns
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Day'] = df['Order Date'].dt.day

print(df["Order Date"].dtype)


#Basic business metrics
print("Total Sales:", df['Sales'].sum())
print("Total Orders:", df['Order ID'].nunique())


#Monthly Sales
monthly_sales = df.groupby('Month')['Sales'].sum()
print(monthly_sales)
#charts
plt.figure()
monthly_sales.plot(kind='bar')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig(r"C:\Users\ALKARAM Computers\Desktop\data Analysis/5_outputs/charts/Monthly_Sales.png")
plt.show()

#top products
top_products = df.groupby('Product Name')['Sales'].sum().nlargest(10)

print(top_products)

plt.figure()
top_products.plot(kind='barh')
plt.title("Top 10 Products")
plt.savefig(r"C:\Users\ALKARAM Computers\Desktop\data Analysis/5_outputs/charts/Top_product.png")
plt.show()

#catogory perfomance
category_sales = df.groupby('Category')['Sales'].sum()

plt.figure()
category_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales by Category")
plt.ylabel("")
plt.savefig(r"C:\Users\ALKARAM Computers\Desktop\data Analysis/5_outputs/charts/SALES_BY_CATOGORY.png")
plt.show()



#plt.savefig("C:\Users\ALKARAM Computers\Desktop\data Analysis/5_outputs/charts/chart.png")