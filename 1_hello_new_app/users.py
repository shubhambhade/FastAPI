from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome Home"}


@app.get("/users")
def get_users():
    return {
        "users": ["Shubham", "Rahul", "Amit"]
    }


@app.get("/login")
def create_user():
    return {
        "message": "login created successfully"
    }

@app.post("/login")
def create_user():
    return {
        "message": "login created successfully"
    }

@app.get("/signup")
def delete_user():
    return {
        "message": "signup deleted successfully"
    }