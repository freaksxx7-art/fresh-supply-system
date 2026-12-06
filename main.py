from fastapi import FastAPI

app = FastAPI(
    title="FreshSupply Core Workflow System",
    description="Fresh Supply System",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "مرحباً بك في نظام FreshSupply Core"}