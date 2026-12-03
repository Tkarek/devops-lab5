from fastapi import APIRouter, HTTPException, Request, status
from pydantic import BaseModel, Field


router = APIRouter(prefix="/users", tags=["users"])


class User(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=1)


@router.get("/{user_id}", response_model=User)
def get_user(user_id: int, request: Request):
    user = request.app.state.users.get(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.post("", response_model=User, status_code=status.HTTP_201_CREATED)
def create_user(user: User, request: Request):
    users = request.app.state.users
    if user.id in users:
        raise HTTPException(status_code=409, detail="User already exists")
    users[user.id] = user.model_dump()
    return user
