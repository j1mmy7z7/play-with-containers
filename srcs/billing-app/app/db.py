import os

from dotenv.main import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

load_dotenv()
db_user = os.getenv("BILLING_DATABASE_USER")
db_name = os.getenv("BILLING_DATABASE")
db_pass = os.getenv("BILLING_DATABASE_PASSWORD")
db_host = os.getenv("BILLING_DATABASE_HOST")

url = URL.create(
    drivername="postgresql",
    username=db_user,
    host=db_host,
    database=db_name,
    password=db_pass,
)

engine = create_engine(url)
