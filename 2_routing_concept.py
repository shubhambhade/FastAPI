from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    try:
        # your code goes here
        return{
            "status":"success",
            "data":{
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