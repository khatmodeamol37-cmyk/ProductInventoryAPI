from fastapi import HTTPException, status


def product_not_found():
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )


def insufficient_stock():
    return HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Insufficient stock available"
    )

def order_dec_asc_stock():
    return HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Order must be asc or desc"
    )

def invalid_sort():
    return HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Invalid sort field"
    )

def product_not_matching():
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="No products found matching your search criteria"
    )
