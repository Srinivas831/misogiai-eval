from fastapi import FastAPI
from pydantic import BaseModel
from rag import rag_main

app = FastAPI(title="SmartFit: AI-Powered Fitness Coach")

class Details(BaseModel):
    name:str
    email:str
    password:str

@app.get("/")
async def read_root():
    return {"Hello": "World"}

class Customer(BaseModel):
    name:str
    email:str
    password:str

# An instance of class User
newuser = Customer()


def create_user(email, username):
    # newuser.cust_id = ObjectId()
    # newuser.cust_email  = email
    # newuser.cust_name = username
    # return dict(newuser)
    # Checks if an email exists from the collection of users
    if connection.db.users.find(
        {'email': data['email']}).count() > 0:
        user_exists = True
        print("Customer Exists")
        return {"message":"Customer Exists"}
    # If the email doesn't exist, create the user
    elif user_exists == False:
        connection.db.users.insert_one(data)
        return {"message":"User Created","email": data['email'], "name": data['name']}

# auth/register
@app.post("/auth/register")
def register_user(details:Details):
    print("user reg details", details)
    return {
        "message":"registered",
        "details":details.name
    }
    

# login
@app.post("/auth/login")
def login_user(login_details:dict):
    print(login_details)
    return {
        "message":"logged in"
    }


# Workout management
@app.get("/workouts")
async def get_all_workouts():
    try:
        print("getting all workouts")
        
        
    except Exception as e:
        print("error",e)
    
    
    
# @chatbot query

@app.post("/chat/ask")
def ask_in_chat(user_query:str):
    if user_query.strip()==None:
        return {
            "message":"Empty query sent"
        }
    res = rag_main.execute_rag_full_pipeline(user_query)
    
    
    