from fastapi import FastAPI, Depends
from models import Product
from database import SessionLocal, engine
import database_model
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ CORS (for React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Create table
database_model.Base.metadata.create_all(bind=engine)


@app.get("/")
def greeting():
    return {"message": "welcome to app"}


# ✅ Initial data
products = [
    Product(id=1, name="Phone", description="a smartphone", price=599.89, quantity=90),
    Product(id=2, name="Laptop", description="a coding laptop", price=10000.90, quantity=89),
    Product(id=3, name="Pen", description="a blank ink pen", price=17.78, quantity=56),
    Product(id=4, name="Table", description="a wooden comfortable chair", price=3656.78, quantity=50),
]


# ✅ DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ Insert initial data (only once)
def init_db():
    db = SessionLocal()
    count = db.query(database_model.ProductDB).count()

    if count == 0:
        for product in products:
            db.add(database_model.ProductDB(**product.model_dump()))
        db.commit()

    db.close()


init_db()


# ✅ GET all products
@app.get("/products/")
def get_all_products(db: Session = Depends(get_db)):
    return db.query(database_model.ProductDB).all()


# ✅ GET product by id
@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(database_model.ProductDB).filter(
        database_model.ProductDB.id == id
    ).first()

    if product:
        return product
    return {"message": "product not found"}


# ✅ CREATE product
@app.post("/products/")
def add_product(product: Product, db: Session = Depends(get_db)):
    new_product = database_model.ProductDB(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product


# ✅ UPDATE product
@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_model.ProductDB).filter(
        database_model.ProductDB.id == id
    ).first()

    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return {"message": "product updated"}

    return {"message": "product not found"}


# ✅ DELETE product
@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_model.ProductDB).filter(
        database_model.ProductDB.id == id
    ).first()

    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "product deleted"}

    return {"message": "product not found"}