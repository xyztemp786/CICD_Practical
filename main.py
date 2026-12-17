from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def home():
    return{
        "message":"Welcome to CI/CD Pipeline Practical",
        "status":"Application Running Successfully"
    }
@app.get("/health")
def health():
    return{
        "message":"API is working properly",
        "status":"Healthy"
    }