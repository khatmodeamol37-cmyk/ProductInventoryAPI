from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductCreate,ProductUpdate
from app.models.product import Product
from app.exceptions import product_not_found, insufficient_stock,order_dec_asc_stock,invalid_sort,product_not_matching
from app.logger import logger
from app.schemas.product import StockUpdate


def create_product_service(
    product: ProductCreate,
    db: Session
):
    new_product = Product(**product.model_dump())

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product





def get_product_by_id_service(
    product_id: int,
    db: Session
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise product_not_found()

    return product


def get_products_service(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    search: str | None = None,
    category: str | None = None,
    sort_by: str = "id",
    order: str = "asc"
):
    query = db.query(Product)

    # Search by product name
    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%")
        )

    # Filter by category
    if category:
        query = query.filter(
            Product.category.ilike(f"%{category}%")
        )

    # Allowed sorting fields
    allowed_sort_fields = {
        "id": Product.id,
        "name": Product.name,
        "price": Product.price,
        "quantity": Product.quantity
    }

    if sort_by not in allowed_sort_fields:
        raise invalid_sort()

    if order not in ["asc", "desc"]:
        raise order_dec_asc_stock()

    sort_column = allowed_sort_fields[sort_by]

    if order == "asc":
        query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(sort_column.desc())

    products = query.offset(skip).limit(limit).all()

    if not products:
        raise product_not_matching()

    return products


def update_product_service(
    product_id: int,
    product: ProductUpdate,
    db: Session
):
    existing_product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not existing_product:
        raise product_not_found()

    update_data = product.model_dump()

    for key, value in update_data.items():
        setattr(existing_product, key, value)

    db.commit()
    db.refresh(existing_product)

    return existing_product


def delete_product_service(
    product_id: int,
    db: Session
):
    logger.info("Deleting product ID: %s", product_id)
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise product_not_found()

    db.delete(product)
    db.commit()
    logger.info("Product deleted successfully: %s", product_id)

    return {
        "message": "Product deleted successfully",
        "product_id": product_id
    }

#check product stock

def check_product_stock_service(
    product_id: int,
    db: Session
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise product_not_found()

    return {
        "product_id": product.id,
        "product_name": product.name,
        "available_quantity": product.quantity
    }

#Increase Product Stock

def increase_product_stock_service(
    product_id: int,
    stock: StockUpdate,
    db: Session
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise product_not_found()

    product.quantity += stock.quantity

    db.commit()
    db.refresh(product)

    return {
        "message": "Stock increased successfully",
        "product_id": product.id,
        "available_quantity": product.quantity
    }


#Decrease Product Stock

def decrease_product_stock_service(
    product_id: int,
    stock: StockUpdate,
    db: Session
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise product_not_found()

    if product.quantity < stock.quantity:
        raise insufficient_stock()

    product.quantity -= stock.quantity

    db.commit()
    db.refresh(product)

    return {
        "message": "Stock decreased successfully",
        "product_id": product.id,
        "available_quantity": product.quantity
    }