from fastapi import APIRouter, Depends, status,Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate
from app.services.product_service import (
    create_product_service,
    get_product_by_id_service,
    get_products_service,
    update_product_service,
    delete_product_service
)

from app.services.product_service import (
    check_product_stock_service,
    increase_product_stock_service,
    decrease_product_stock_service
)

from app.schemas.product import StockUpdate



router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    return create_product_service(product, db)


@router.get(
    "/{product_id}",
    response_model=ProductResponse
)
def get_product_by_id(
    product_id: int,
    db: Session = Depends(get_db)
):
    return get_product_by_id_service(product_id, db)



@router.get("", response_model=list[ProductResponse])
def get_products(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    search: str | None = None,
    category: str | None = None,
    sort_by: str = Query(default="id"),
    order: str = Query(default="asc"),
    db: Session = Depends(get_db)
):
    return get_products_service(
        db=db,
        skip=skip,
        limit=limit,
        search=search,
        category=category,
        sort_by=sort_by,
        order=order
    )


@router.put(
    "/{product_id}",
    response_model=ProductResponse
)
def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):
    return update_product_service(
        product_id,
        product,
        db
    )


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    return delete_product_service(product_id, db)

#check Stock

@router.get("/{product_id}/stock")
def check_product_stock(
    product_id: int,
    db: Session = Depends(get_db)
):
    return check_product_stock_service(product_id, db)

#Increase Stock

@router.patch("/{product_id}/stock/increase")
def increase_product_stock(
    product_id: int,
    stock: StockUpdate,
    db: Session = Depends(get_db)
):
    return increase_product_stock_service(
        product_id, stock, db
    )


#Decrease Stock

@router.patch("/{product_id}/stock/decrease")
def decrease_product_stock(
    product_id: int,
    stock: StockUpdate,
    db: Session = Depends(get_db)
):
    return decrease_product_stock_service(
        product_id, stock, db
    )