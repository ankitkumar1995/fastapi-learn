from fastapi import FastAPI
app = FastAPI()

# Home Route    
@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}

# About Route
@app.get("/about")
def about():
    return {"message": "This is a simple FastAPI application."}

# Users Route
@app.get("/users")
def get_users():
    users = [
        {"id": 1, "name": "Alice"},
        {"id": 2, "name": "Bob"},
        {"id": 3, "name": "Charlie"}
    ]
    return {"users": users}

# Interview questions
# 1. What is API and how does FastAPI help in building APIs?
# 2. What is routes?
# 3. What is GET and POST methods in HTTP?
# 4. Basic Structure of FastAPI application.
# 5. How to run a FastAPI application?
# 6. Why use jsonable responses in APIs?
# 7. Why fastapi return json response by default?
# 8. What is swagger and how it is used in FastAPI?
# 9. How to handle errors in FastAPI?


