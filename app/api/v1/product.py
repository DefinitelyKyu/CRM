from fastapi import APIRouter
from app.schemas.product_schema import ProductCreate
from app.services.product_service import get_products, create_product

router = APIRouter(prefix="/api/products", tags=["products"])

@router.get("")
def get():
    return get_products()

@router.post("")
def create(data: ProductCreate):
    return create_product(data.dict())