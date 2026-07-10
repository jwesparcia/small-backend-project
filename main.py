from fastapi import FastAPI

app = FastAPI()

@app.get("/first-endpoint")
def first_endpoint():
        return {"message": "Hello, this is my first endpoint!"}

@app.get("/second-endpoint")
def second_endpoint(): 
         return {"message": "This is my second endpoint, goodbye!"}
     
