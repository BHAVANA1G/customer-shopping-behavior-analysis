import os 
from dotenv import load_dotenv

import pandas as pd
import mysql.connector
from sqlalchemy import create_engine
database ="customer_behavior_db"
load_dotenv()
database=os.getenv("DB_NAME")
host=os.getenv("DB_HOST")
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
conn = mysql.connector.connect(
    host = host,
    user = user,
    password = password,
    database = database
)
#bridge between pandas and mysql
engine = create_engine(f"mysql+mysqlconnector://{user}:{password}@{host}/{database}")
df= pd.read_csv('customer_shopping_behavior.csv')
print(df.head()) # top 5 rows
df.info() # about the information of the data set
df.describe(include='all') #summary of the statistics of numerical columns and categorical columns 
#check missing values
df.isnull().sum()
df['Review Rating']=df.groupby('Category')['Review Rating'].transform(lambda x:x.fillna(x.median()))
df.isnull().sum()
# code consistent snake case
df.columns=df.columns.str.lower()
df.columns=df.columns.str.replace(' ','_')
# to selectively rename the column name
df= df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})
df.columns
# create a column age group
labels=['Young Adult','Adult','Middle-aged','Seinor']
df['age_group']=pd.qcut(df['age'],q=4,labels=labels)
df[['age','age_group']].head(10)
#create column purchase_frequency_days
frequency_mapping={
    'Fortnightly':14,
    'Weekly':7,
    'Monthly':30,
    'Quarterly':90,
    'Bi-Weekly':14,
    'Annually':365,
    'Every 3 months':90
    }
df['purchase_frequency_days']=df['frequency_of_purchases'].map(frequency_mapping)
df[['purchase_frequency_days','frequency_of_purchases']].head(10)
#checking if actually promocde and discount are equal and needed
(df['discount_applied']==df['promo_code_used']).all()
#dropping a column
df=df.drop('promo_code_used',axis=1)
print(df.columns)
#load df into mysql
df.to_sql("customer",engine, if_exists='replace', index=False)
print(f"data successfully loaded into table ,customer in database '{database}'.")