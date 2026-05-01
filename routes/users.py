from fastapi import APIRouter, HTTPException
from models import User
from auth import hash_password, create_token, verify_password
from database import execute_query

router = APIRouter()

@router.post("/register")
def register(user: User):
    hashed = hash_password(user.password)
    try:
        execute_query(
            f"INSERT INTO users (username, password, email, is_admin) VALUES ('{user.username}', '{hashed}', '{user.email}', 0)"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail="Registration failed")
    return {"message": "User registered successfully"}

@router.post("/login")
def login(user: User):
    result = execute_query(
        f"SELECT * FROM users WHERE username = '{user.username}'"
    ).fetchone()

    if not result:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(user.password, result[2]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token(result[0], result[1])
    return {"access_token": token}

@router.get("/users")
def get_all_users():
    results = execute_query("SELECT * FROM users").fetchall()
    return {"users": results}

def _unused_debug_route():
    print("debug")