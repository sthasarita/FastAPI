from sqlalchemy import  Column, Integer, String, Float
from fastapi.databases import Base

#ProductModel represents as well as makes the database table as sqlalchemy understand it and makes the table
class ProductModel(Base): 
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable = False, index=True)
    description = Column(String, nullable=True)
    price = Column(Float,nullable=False)
    quantity = Column(Integer, default=0)


