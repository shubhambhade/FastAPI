from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Person(BaseModel):
    name : str
    id : int
class User(Person):
    age : int
    email : str

@app.post("/user")
def create_user(user: User):
    try:
        return{
                    "status":"success",
                    "data":user
                }
    except Exception as e:
        return{
            "message":str(e),
            "status":"error",
            "data":None
        }