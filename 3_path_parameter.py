from fastapi import FastAPI

app = FastAPI()

@app.get("/user/{id}")
def read_root(id:int):
    try:
        # your code goes here
        # print(id) # => print data in terminal
        return{
            "status":"success",
            "data":{
                "id":id,
                "email":"example@gmail.com",
                "name":"sham",
                "age":30
            }
        }
    except Exception as msg:
        return{
            "message":str(msg),
            "status":"error",
            "data":None
        }