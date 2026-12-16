from models import Product
from schemas import ProductCreate
from sqlalchemy.orm import Session

def insertProduct(product: ProductCreate, db: Session):
    total = product.price * product.quantity
    discount = 0.0
    if total < 20000:
        discount = (total * 15) / 100
    elif total >= 20000 and total < 50000:
        discount = (total * 21) / 100
    elif total >= 50000:
        discount = (total * 31) / 100
    gst = (total * 18) / 100
    final_bill = (total - discount) + gst
    new_product = Product(
        pid=product.pid,
        name=product.name,
        price=product.price,
        quantity=product.quantity,
        total=total,
        discount=discount,
        gst=gst,
        final_bill=final_bill
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def getOneProduct(id: int, db: Session):
    return db.query(Product).filter(Product.id == id).first()

def getAllProducts(db: Session):
    return db.query(Product).all()

def delete_product(db: Session, id: int):
    db_product = db.query(Product).filter(Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return True
    return False

def update_product(db: Session, id: int, product: ProductCreate):
    db_product = db.query(Product).filter(Product.id == id).first()
    if db_product:
        total = product.price * product.quantity
        discount = 0.0
        if total < 5000:
            discount = (total * 15) / 100
        elif total >= 5000 and total < 10000:
            discount = (total * 21) / 100
        elif total >= 10000 and total < 20000:
            discount = (total * 31) / 100
        elif total >= 20000:
            discount = (total * 35) / 100
        gst = (total * 18) / 100
        final_bill = (total - discount) + gst

        db_product.pid = product.pid
        db_product.name = product.name
        db_product.price = product.price
        db_product.quantity = product.quantity
        db_product.total = total
        db_product.discount = discount
        db_product.gst = gst
        db_product.final_bill = final_bill

        db.commit()
        db.refresh(db_product)
    return db_product