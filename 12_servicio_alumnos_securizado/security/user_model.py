
from pydantic import BaseModel 
class User(BaseModel):
    username: str
    role: str
    
class UserDto(BaseModel):
    username: str
    password: str 