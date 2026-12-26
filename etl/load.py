import os

from sqlalchemy import create_engine
from sqlalchemy.engine import URL

def load(df):
    url = URL.create(
        drivername="mysql+pymysql",
        username="root",
        password=os.environ["MYSQL_PASSWORD"],   # special characters like @ are fine here
        host="localhost",
        port=3306,
        database="olist_dw",
    )
    engine = create_engine(url)
    df.to_sql("clean_orders", engine, if_exists="replace", index=False) 


