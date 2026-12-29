from fastapi import APIRouter, HTTPException
from apps.products.schemas import ProductCreate, ProductRead


router_products = APIRouter()


temp_products: list[ProductRead] = [
    ProductRead(
        id=1,
        title="Бездротові навушники",
        description="Шумопридушення, до 30 годин роботи",
        price=129.99,
        category="Гарнітура",
        in_stock=True,
    ),
    ProductRead(
        id=2,
        title="Механічна клавіатура",
        description="Компактна 75%",
        price=89.50,
        category="Гарнітура",
        in_stock=True,
    ),
]


@router_products.get('/', response_model=list[ProductRead])
def get_products(category: str | None = None):
    if category:
        return [p for p in temp_products if p.category.lower() == category.lower()]
    return temp_products


@router_products.get('/{product_id}', response_model=ProductRead)
def get_product_by_id(product_id: int):
    for product in temp_products:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Товар не знайден")


@router_products.post('/create', response_model=ProductRead, status_code=201)
def create_product(product_data: ProductCreate):
    new_product = ProductRead(
        id=len(temp_products) + 1,
        **product_data.model_dump(),
    )
    temp_products.append(new_product)
    return new_product
