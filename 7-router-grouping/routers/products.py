from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

productsRouter = APIRouter()

class Product(BaseModel):
    name: str
    price: float
    category: str
    description: Optional[str] = None


@productsRouter.get("/")
def get_products():
    return {
        "status": "success",
        "message": "All products fetched successfully"
    }


@productsRouter.get("/{product_id}")
def get_product(product_id: int):
    return {
        "status": "success",
        "product_id": product_id
    }


@productsRouter.post("/")
def create_product(product: Product):
    return {
        "status": "success",
        "message": "Product created successfully",
        "product": product
    }


@productsRouter.put("/{product_id}")
def update_product(product_id: int, product: Product):
    return {
        "status": "success",
        "message": "Product updated successfully",
        "product_id": product_id,
        "product": product
    }


@productsRouter.delete("/{product_id}")
def delete_product(product_id: int):
    return {
        "status": "success",
        "message": "Product deleted successfully",
        "product_id": product_id
    }