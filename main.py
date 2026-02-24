from fastapi import FastAPI 
from routers import auth, detect, history

app = FastAPI(title="EcoSwap API")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(detect.router, prefix="/detect", tags=["Detection"])
app.include_router(history.router, prefix="/history", tags=["History"])

@app.get("/")
def root():
    return {"message":"Ecoswap API Is Running"}