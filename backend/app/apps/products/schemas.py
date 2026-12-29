from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    title: str = Field(..., min_length=2, max_length=150)
    description: str | None = None
    price: float = Field(..., gt=0)
    category: str = "загальне"
    in_stock: bool = True


class ProductRead(ProductCreate):
    id: int
    image_url: str | None = None

    class Config:
        from_attributes = True

