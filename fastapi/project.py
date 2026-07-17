from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from fastapi.databases import engine, Base, get_db
from models import ProductModel
from schemas import ProductCreate
import models #python opens models.py as a result of which Base knows the table products 

app = FastAPI()

# Base is parent class.
# It knows every model that inherited from it.

# Metadata means information about tables.

# create_all = Create every table that doesn't already exist."

# bind=engine defines the place where the database tables should be created
Base.metadata.create_all(bind=engine)

#home route
@app.get("/")
def home():
    return {"status" : "This is home route"}

#db is just a variable and Session is type hint 
# Depends tells the fastapi to run the get_db function at first rather than the route
@app.get("/products")
async def read_products(db: Session = Depends(get_db)):
    products = db.query(ProductModel).all()
    return {
        "message": "Products retrieved", 
        "params": "",
        "db_status": "Database session is active",
        "products" : products
    }


@app.get("/orders/")
async def read_orders(
    db: Session = Depends(get_db)
):
    return {
        "message": "Orders retrieved", 
        "params": "",
        "db_status": "Database session is active"
    }



@app.post("/products")
async def create_product(product : ProductCreate, db: Session = Depends(get_db)):
    new_product = ProductModel(
        name = product.name, 
        description = product.description,
        price = product.price,
        quantity = product.quantity
    )
    db.add(new_product)#This does not save anything yet.
           # It tells SQLAlchemy:
           # "I plan to insert this object."
    db.commit() #This is the actual save.
    db.refresh(new_product)#SQLAlchemy asks the database:
         # "Give me the newest version of this row."
    return new_product
