from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class Product(BaseModel):
    name : str
    price : int
    weight : Optional[int] = 67

@app.post("/product/{product_id}")
def product_information(product_id : int, category:str, product:Product):
    if product_id <= 100:
        raise ValueError("product id should be less than 100")
    return{
        "status":"success",
        "path parameter" : {
            "product id": product_id
            },
        "query parameter":{
                "category":category
        },
        "body parameter":{
            "name":product.name,
            "price":product.price,
            "weight": product.weight
        }
    }

