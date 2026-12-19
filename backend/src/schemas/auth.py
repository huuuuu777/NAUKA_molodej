from pydantic import BaseModel
from fastapi.security import OAuth2PasswordRequestForm


class LoginSchema(BaseModel):
    email: str
    password: str