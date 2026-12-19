from datetime import datetime
from pydantic import BaseModel, ConfigDict


class UserResponseSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    middle_name: str | None
    email: str
    role_id: int | None
    is_active: bool
    is_anonymous: bool
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )

