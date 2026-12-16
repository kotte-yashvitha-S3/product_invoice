
from fastapi import FastAPI,Depends,HTTPException
from database import Base,engine,create_engine,get_db
from schemas import ProductCreate,ProductResponse
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware 

import crud
import models
# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(
    title="Product Invoice API",
    description="Product Invoice CRUD Application",
    version="1.0"
)
# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/test")
def home():
    return{
        "message":"Welcome To Product Invoice Application"
    }
@app.post("/save",response_model=ProductResponse)
def saveProduct(product:ProductCreate,db:Session=Depends(get_db)):
    return crud.insertProduct(product,db)
#GET ONE RECORD
@app.get("/getOne/{id}", response_model=ProductResponse)
def getProduct(id: int, db: Session = Depends(get_db)):
    product = crud.getOneProduct(id, db)
    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return product

# GET ALL RECORDS
@app.get("/getAll", response_model=list[ProductResponse])
def getAll(db: Session = Depends(get_db)):
    return crud.getAllProducts(db)


@app.delete("/delete/{id}")
def delete_product(id: int,db: Session = Depends(get_db)):
    result = crud.delete_product(db,id)
    if not result:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return {
        "message": "Product deleted successfully"

    }

# ==========================================
# UPDATE PRODUCT
# ==========================================

@app.put("/update/{id}",response_model=ProductResponse)
def update_product(id: int,product: ProductCreate,db: Session = Depends(get_db)):
    updated_product = crud.update_product(db,id,product)
    if not updated_product:

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return updated_product

