# import libraries
!pip install kaggle


import kaggle


!kaggle datasets download ankitbansal06/retail-orders -f orders.csv

#extract file from zip file
import zipfile
zip_ref = zipfile.ZipFile('orders.csv.zip') 
zip_ref.extractall() # extract file to dir
zip_ref.close() # close file

#read data from the file and handle null values
import pandas as pd

df= pd.read_csv('orders.csv')
# df.head(50)
df = pd.read_csv('orders.csv',na_values=['Not Available','unknown'])

df['Ship Mode'].unique()

#rename columns names ..make them lower case and replace space with underscore
# df
df.rename(columns={'Order Id':'order_id', 'City':'city'})
df.columns=df.columns.str.lower()
df.columns=df.columns.str.replace(' ','_')
df.head(5)

#derive new columns discount , sale price and profit
df['discount']=df['list_price']*df['discount_percent']*.01
# df
df['sale_price']= df['list_price']-df['discount']
df['profit']=df['sale_price']-df['cost_price']
df


df.dtypes

#convert order date from object data type to datetime
df['order_date']=pd.to_datetime(df['order_date'],format="%Y-%m-%d")

df.dtypes

df

#drop cost price list price and discount percent columns
df.drop(columns=['list_price','cost_price','discount_percent'])

df

#drop cost price list price and discount percent columns
df.drop(columns=['list_price','cost_price','discount_percent'],inplace=True)

df

!pip install sqlalchemy mysql-connector-python

import sqlalchemy as sal


# import os
# print(os.getenv("MYSQL_USER"))

import os
from urllib.parse import quote_plus
import sqlalchemy as sal
from sqlalchemy import text

# Read credentials from environment variables
user = os.getenv("MYSQL_USER")
pwd = quote_plus(os.getenv("MYSQL_PASSWORD"))  # safely encodes special characters

# Create SQLAlchemy engine
engine = sal.create_engine(
    f"mysql+mysqlconnector://{user}:{pwd}@127.0.0.1:3306/sql_python_project"
)

# Connect and test
with engine.connect() as conn:
    print(f"Connected to MySQL as {user} successfully!")
    result = conn.execute(text("SELECT 1")).fetchone()
    print(f"Test query result: {result}")



#load the data into sql server using append option
# df.to_sql('df_orders', con=conn , index=False, if_exists = 'append')
df.to_sql(
    name='df_orders',
    con=engine,      # pass engine, not conn
    index=False,
    if_exists='append'
)



