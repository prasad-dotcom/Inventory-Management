from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = ("postgresql://postgres:Prasad@localhost:5432/Inventory_detail")
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine )
