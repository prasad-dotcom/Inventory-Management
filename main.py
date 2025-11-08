from  fastapi import Depends,FastAPI;
from models import Product;
from fastapi.middleware.cors import CORSMiddleware;
import database_models;
from database import session, engine;
from sqlalchemy.orm import Session

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    )

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return ("Welcome to FASTAPI web")


products = [
    Product(id =1,name = "phone",description ="budget phone", price =99, quantity =10),
    Product(id =2,name ="shoes",description ="sport shoes" , price =250,quantity =18),
    Product(id=3, name="watch", description ="smart watch", price =199, quantity =25),
    Product(id=4, name="laptop", description ="gaming laptop", price =999, quantity =5),
    Product(id=5, name="headphones", description ="wireless headphones", price =149, quantity =30)
]

def init_db():
    db = session()
    count = db.query(database_models.Product).count
    
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
    
    db.commit()
    
init_db()


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
    

@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products


@app.get("/product/{id}")

def get_product_by_id(id:int, db:Session = Depends(get_db)):
    
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    
    if db_product:
        return db_product
            
        
    return "product not found"


@app.post("/product")
def add_product(product:Product,db:Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/product/{id}")
def update_product(id:int, product:Product,db:Session = Depends(get_db)):
    
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated"
    else:
        return "No product found"

@app.delete("/product/{id}")
def delete_product(id:int, db:Session = Depends(get_db)):
    
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted"
    else:
        return "Product Not deleted"
    
@app.get("/learn/{first_name}/{last_name}")
def get_full_name(first_name : str,last_name : str):
    full_name = first_name.title() + " " + last_name.title()
    return full_name

@app.get("/learning/{name}/{age}")
def get_name_with_age(name:str, age:int):
    #name_with_age = name + " " + age #gives us the type error
    name_with_age = name + " age is  " + str(age)
    return name_with_age



    