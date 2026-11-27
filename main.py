from fastapi import FastAPI
app = FastAPI()

@app.get("/user/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}

# Interview Question
# 1. What is  Path parameter in FastAPI? What are the real use cases of Path parameter in FastAPI?
# 2. Difference between Path parameter and Query parameter in FastAPI?
# 3. How to validate Path parameters in FastAPI?
