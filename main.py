from fastapi import FastAPI
app = FastAPI()

@app.get("/users")
def get_users(name: str=None):
    return {"name": name}

@app.get("/products")
def get_products(limit: int=10):
    return {"limit": limit}

@app.get("/product")
def get_product(name: str=None,price: float=0.0):
    return {"name": name, "price": price}
# Interview Questions
# 1. What is Query Parameters in FastAPI?
# 2. How do you define optional query parameters in FastAPI?
# 3. How do you define required query parameters in FastAPI?
# 4. How do you set multiple query parameters in FastAPI?
# 5. Real-world example of using query parameters in FastAPI.

