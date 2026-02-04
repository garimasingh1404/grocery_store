from fastapi import FastAPI
from database import init_db
from products import product_controller
from users import user_controller
from src.orders.order_controller import router as order_router

app = FastAPI()

# Routers
app.include_router(
    product_controller.router,
    prefix="/products",
    tags=["Products"]
)

app.include_router(
    user_controller.router,
    prefix="/users",
    tags=["Users"]
)

# Startup: create tables
@app.on_event("startup")
async def startup():
    await init_db()

@app.on_event("shutdown")
async def shutdown():
    from database import engine
    await engine.dispose()

# Simple home route
@app.get("/")
async def home():
    return {"message": "Grocery Store API running!"}

# Run app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
    
app.include_router(order_router)
