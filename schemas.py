from pydantic import BaseModel
import regex

class UserCreate(BaseModel):
    email: regex=r'^[\w\.-]+@[\w\.-]+\.\w{2,4}$'
    password: str

class Login(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str
