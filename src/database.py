from sqlalchemy import create_engine
from sqlalchemy.orm import Session,sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import psycopg
from psycopg.rows import dict_row
import os
import time
from .config import settings

# SQLALCHEMY_DATABASE_URL='postgresql://<username>:<password>@<ip-address/hostname>/<database name>'
SQLALCHEMY_DATABASE_URL=f'postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'


engine = create_engine(SQLALCHEMY_DATABASE_URL)


SessionLocal=sessionmaker(bind=engine,autoflush=False)


Base=declarative_base()


def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# # ^ this is database connection :
# while True:
#     try:
#         conn = psycopg.connect(os.getenv("DATABASE_CONNECTION"), row_factory=dict_row)

#         cursor = conn.cursor()

#         print("Database connection was successful!")

#         break

#     except Exception as error:

#         print(f"Connecting to database failed")
#         print(f"Error :", error)
#         time.sleep(2)




























