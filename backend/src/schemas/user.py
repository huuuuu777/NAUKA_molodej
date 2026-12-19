from pydantic import BaseModel
from pydantic import EmailStr
from pydantic import Field


class UserRegisterSchema(BaseModel):

    first_name: str = Field(
        min_length=2,
        max_length=20
    )

    last_name: str = Field(
        min_length=2,
        max_length=40
    )

    middle_name: str | None = None

    email: EmailStr

    password: str = Field(
        min_length=8
    )


