from fastapi import FastAPI
from routes import user_routes

app = FastAPI()

app.include_router(user_routes.router, prefix="/users", tags=["users"])

@app.get("/")
async def root():
    return {"message": "Hello World"}
