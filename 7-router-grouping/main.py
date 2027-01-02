from fastapi import FastAPI
from .routers import users, products
app = FastAPI()

app.include_router(users.userRouter,prefix="/users",tags=["Users"])
app.include_router(products.productsRouter,prefix="/products",tags=["Products"])

@app.get("/")
def home():
    return {"message": "Welcome"}