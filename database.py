from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:Bhaut%402005@localhost:5432/Fastapi"
engine = create_engine(db_url)
session  = sessionmaker(autocommit = False , autoflush= False , bind = engine)