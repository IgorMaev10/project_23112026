from fastapi import APIRouter, HTTPException
from apps.users.schemas import UserCreate, UserRead, UserLogin


temp_list_of_users: list[dict] = []

router_users = APIRouter()

@router_users.post('/create', response_model=UserRead)
def create_user(user_data: UserCreate):
    for existing in temp_list_of_users:
        if existing["email"] == user_data.email:
            raise HTTPException(status_code=400, detail="користувач вже існує")

    new_user = {
        "id": len(temp_list_of_users) + 1,
        "email": user_data.email,
        "username": user_data.username,
        "password": user_data.password,
    }
    temp_list_of_users.append(new_user)
    return new_user

@router_users.post('/login')
def login_user(credentials: UserLogin):
    for user in temp_list_of_users:
        if user["email"] == credentials.email and user["password"] == credentials.password:
            return {
                "message": "Ви успішно ввійшли",
                "user": UserRead(**user),
            }
    raise HTTPException(status_code=401, detail="Неправельна пошта або пароль")
