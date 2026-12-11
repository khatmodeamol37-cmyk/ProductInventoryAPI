


from fastapi import FastAPI
from app.exception_handlers import global_exception_handler
from app.logger import logger
from app.middleware import request_middleware
from app.routers.products import router as product_router

app = FastAPI(title="Product Inventory API",
              description="API for managing product inventory",
              version="1.0.0")
app.middleware("http")(request_middleware)
app.include_router(product_router)
app.add_exception_handler(
    Exception,
    global_exception_handler
)

products = []
next_product_id = 1


@app.get("/")
def home():
    logger.info("Home endpoint accessed")
    return{
        "message": "Welcome to Product Inventory API",
        "status": "success"
    }

@app.get("/test-error")
def test_error():
    raise ValueError("This is a test error")


