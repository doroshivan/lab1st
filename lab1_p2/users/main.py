import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

STUDENT_N = int(os.getenv("STUDENT_N", "3"))
app = FastAPI(title=f"User Profile Service N{STUDENT_N}")


class UserCreate(BaseModel):
    name: str
    email: str
    phone: str


BASE_ID = 100 * STUDENT_N
USERS = {
    BASE_ID + 1: {
        "id": BASE_ID + 1,
        "name": "Олена Коваленко",
        "email": "olena@example.com",
        "phone": "+380501112233",
    },
    BASE_ID + 2: {
        "id": BASE_ID + 2,
        "name": "Андрій Мельник",
        "email": "andrii@example.com",
        "phone": "+380672223344",
    },
}


@app.post("/users", status_code=201)
def create_user(user: UserCreate):
    next_id = max(USERS.keys(), default=BASE_ID) + 1
    new_user = {
        "id": next_id,
        "name": user.name,
        "email": user.email,
        "phone": user.phone,
    }
    USERS[next_id] = new_user
    return {"student_id": STUDENT_N, "user": new_user}


@app.get("/users/{user_id}/contact")
def get_user_contact(user_id: int):
    if user_id not in USERS:
        raise HTTPException(status_code=404, detail="User not found")
    u = USERS[user_id]
    return {
        "student_id": STUDENT_N,
        "user_id": u["id"],
        "name": u["name"],
        "email": u["email"],
        "phone": u["phone"],
    }
