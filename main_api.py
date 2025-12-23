from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random

app = FastAPI(title="LoreCraft API")

users_db = []
subscriptions_db = []

class UserSignup(BaseModel):
    username: str
    password: str
    role: str 

class UserLogin(BaseModel):
    username: str
    password: str

class Subscription(BaseModel):
    username: str
    plan_name: str
    price: float

AVAILABLE_GAMES = [
    {"id": 1, "title": "Mystic Dungeon", "genre": "Dungeon Crawler", "rating": 4.8},
    {"id": 2, "title": "Cyber Village", "genre": "Cozy Sim", "rating": 4.5},
    {"id": 3, "title": "Aether Quest", "genre": "RPG", "rating": 4.9}
]

CREATOR_TEMPLATES = [
    {"id": 101, "name": "Fantasy Quest Hub", "complexity": "Low"},
    {"id": 102, "name": "Cozy Village Template", "complexity": "Medium"},
    {"id": 103, "name": "Dungeon Crawler Kit", "complexity": "High"}
]


@app.get("/")
def read_root():
    return {"message": "Welcome to LoreCraft API"}

@app.post("/signup")
def signup(user: UserSignup):
    for u in users_db:
        if u["username"] == user.username:
            raise HTTPException(status_code=400, detail="User already exists")
    
    users_db.append(user.dict())
    return {"message": f"Welcome to LoreCraft, {user.role}!", "user": user}

@app.post("/login")
def login(user: UserLogin):
    for u in users_db:
        if u["username"] == user.username and u["password"] == user.password:
            return {"token": "fake-jwt-token", "role": u["role"], "username": u["username"]}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.post("/subscribe")
def subscribe(sub: Subscription):
    subscriptions_db.append(sub.dict())
    return {"message": f"Successfully subscribed to {sub.plan_name} plan!"}

@app.get("/player/dashboard")
def get_player_dashboard(username: str):
    user_sub = next((s for s in subscriptions_db if s["username"] == username), None)
    is_subscribed = user_sub is not None
    return {
        "is_subscribed": is_subscribed,
        "subscription": user_sub,
        "games": AVAILABLE_GAMES if is_subscribed else []
    }

@app.get("/creator/dashboard")
def get_creator_dashboard(username: str):
    user_sub = next((s for s in subscriptions_db if s["username"] == username), None)
    return {
        "subscription": user_sub,
        "credits": 500 if user_sub else 0,
        "templates": CREATOR_TEMPLATES,
        "market_earnings": random.randint(0, 1500) 
    }

@app.post("/creator/generate_ai")
def generate_ai_asset(prompt: str):
    return {
        "result": f"Success! Generated a prototype based on: '{prompt}'",
        "assets_created": ["3D Environment Mesh", "NPC Interaction Graph", "Quest Log Logic"]
    }