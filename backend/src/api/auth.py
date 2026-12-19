from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from src.database.dependencies import get_db
from src.services.auth_service import AuthService

from src.core.dependencies import get_current_user
from src.models.user import User 
from src.schemas.user_response import UserResponseSchema
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(
    prefix='/auth',
    tags=['Auth']
)

from src.schemas.user import UserRegisterSchema


@router.post('/register')
def register_user(
    user: UserRegisterSchema,
    db: Session = Depends(get_db),
):
    created_user = AuthService.register_user(
        db=db,
        first_name=user.first_name,
        last_name=user.last_name,
        middle_name=user.middle_name,
        email=user.email,
        password=user.password,
    )

    return {
        'message': 'Регистрация получена',
        'email': created_user.email
    }

@router.post('/login')
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    return AuthService.login(
        db=db,
        email=form_data.username,
        password=form_data.password,
    )

@router.get('/me',
    response_model=UserResponseSchema
            )
def get_me(
    current_user: User = Depends(get_current_user)
):
    return current_user