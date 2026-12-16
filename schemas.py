from pydantic import BaseModel

class ProductCreate(BaseModel):
    pid:int
    name:str
    price:float
    quantity:int

class ProductResponse(BaseModel):
    id:int
    pid:int
    name:str
    price:float
    quantity:int
    total:float
    discount:float
    gst:float
    final_bill:float
class Config:
        from_attributes = True
