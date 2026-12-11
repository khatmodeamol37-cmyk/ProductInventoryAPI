from pydantic import BaseModel,Field,ConfigDict

class ProductCreate(BaseModel):
    name:str = Field(min_length=2,max_length=100)
    description:str | None = None
    price:float = Field(gt = 0)
    quantity:float = Field(ge = 0)
    category:str = Field(min_length=2,max_length=100)
    brand: str | None = Field(default=None, max_length=100)

class ProductUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = None
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    category: str = Field(min_length=2, max_length=50)
    brand: str | None = Field(default=None, max_length=100)



class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    price: float
    quantity: int
    category: str
    brand: str | None = None

    model_config = ConfigDict(from_attributes=True)



class StockUpdate(BaseModel):
    quantity: int = Field(gt=0)
