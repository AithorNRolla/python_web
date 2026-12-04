from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from user_model import UserDto,User
from security.security_config import autenticar 

routerlogin = APIRouter()

@routerlogin.post("/login")

def login(userDto:UserDto):
    user:User = autenticar(userDto.username, userDto.password)
    if not user:
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")

    token = crear_token(user)
    return {"access_token": token, "token_type": "bearer"} 