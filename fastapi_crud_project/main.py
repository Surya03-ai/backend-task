from fastapi import FastAPI
from pydantic import BaseModel
from typing import List,Optional
from pymongo import MongoClient

class UserBase(BaseModel):
    name: str
    role: str
    experience: int
    skills: Optional[List[str]]=None

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: str

    class Config:
        from_attributes = True

app = FastAPI()

# MongoDB connection
client = MongoClient("mongodb://localhost:27017")

db = client["practice_db"]
collection = db["users"]
# Create Operation (POST)
@app.post("/users")
def create_user(user: UserCreate):
    collection.insert_one(user.dict())
    return {"message": "User created successfully"}
# READ Operation (GET)
@app.get("/users")
def get_users():
    users = []
    for doc in collection.find():
        doc["_id"] = str(doc["_id"])
        doc["id"] = doc["_id"]
        del doc["_id"]
        users.append(User(**doc))
    return users
# UPDATE Operation (PUT)
@app.put("/users/{name}")
def update_user(name: str, user: UserBase):
    collection.update_one({"name": name}, {"$set": user.dict()})
    return {"message": "User updated successfully"}
# DELETE Operation (DELETE)
@app.delete("/users/{name}")
def delete_user(name: str):
    collection.delete_one({"name": name})
    return {"message": "User deleted"}