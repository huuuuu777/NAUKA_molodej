from fastapi import FastAPI
from src.api.auth import router as auth_router

from pydantic import BaseModel
from pydantic import EmailStr

from src.api.projects import router as projects_router

app = FastAPI(
    title='Science Platform API',
    version='0.1.0'
)

class LoginSchema(BaseModel):

    email: EmailStr

    password: str


@app.get('/')
async def root():
    return {
        'message': 'Science Platform API is running'
    }

app.include_router(auth_router)
app.include_router(projects_router)