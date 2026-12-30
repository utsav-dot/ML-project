import os
import sys
from src.ml_project.exceptions import CustomException
from src.ml_project.logger import logging
import pandas as pd

from dotenv import load_dotenv
import pymysql

load_dotenv()

host=os.getenv('host')
user=os.getenv('user')
password=os.getenv('password')
db=os.getenv('db')

def read_data_mysql():
    try:
        connection=pymysql.connect(
            host=host,
            user=user,
            password=password,
            db=db
        )
        logging.info("Connection to mysql database is successful")
        df=pd.read_sql_query("select * from student_performance",connection)
        print(df.head())

        return df
    except Exception as e:
        raise CustomException(e,sys)