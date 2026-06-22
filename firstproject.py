from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "hey surya study the FastAPI! it will be helpful for your future"}