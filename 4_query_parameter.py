from fastapi import FastAPI

app = FastAPI()

@app.get("/user")
def read_root(id:int,name:str,age:int):
    try:
        # your code goes here
        return{
            "status":"success",
            "data":{
                "id":id,
                "email":"example@gmail.com",
                "name":name,
                "age":age
            }
        }
    except Exception as msg:
        return{
            "message":str(msg),
            "status":"error",
            "data":None
        }