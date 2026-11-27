from fastapi import FastAPI
from pydantic import BaseModel

class User(BaseModel):
    name: str
    email: str

class Post(BaseModel):
    title: str
    content: str

app = FastAPI()


# @app.post("/create-user")
# def create_user(name: str, email: str):
#     return {"message": f"User {name} with email {email} created successfully."}

@app.post("/create-user")
def create_user(user: User):
    return {"message": f"User {user.name} with email {user.email} created successfully."}
# @app.post("/create-post")
# def create_post(post: dict):
#     print(f"Creating post: {post}")
#     return {"post": post}

@app.post("/create-post")   
def create_post(post: Post):
    print(f"Creating post: {post}")
    return {"post": post}
# Interview Questions
# 1. What is Request Body in FastAPI?
# 2. What is the difference between Request Body and Query Parameters in FastAPI?
# 3. How do you define a Request Body in FastAPI?
# 4. How do you validate the data in the Request Body in FastAPI?
# 5. How do you handle nested data structures in the Request Body in FastAPI?
# 6. How do you handle optional fields in the Request Body in FastAPI?
# 7. How do you handle default values in the Request Body in FastAPI?
# 8. How do you handle file uploads in the Request Body in FastAPI?
# 9. What is difference between dict and pydantic model in FastAPI?
