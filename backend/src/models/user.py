from datetime import datetime, UTC

from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from src.database.base import Base

class User(Base):

    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    first_name: Mapped[str] = mapped_column(
        String(30)
    )

    last_name: Mapped[str] = mapped_column(
        String(40)
    )

    middle_name: Mapped[str | None] = mapped_column(
        String(40),
        nullable=True
    )

    university_id: Mapped[int | None] = mapped_column(
        ForeignKey('universities.id'),
        nullable=True
    )

    role_id: Mapped[int | None] = mapped_column(
        ForeignKey('roles.id'),
        nullable=True
    )

    university = relationship(
        'University',
        back_populates='users'
    )

    role = relationship(
        'Role',
        back_populates='users'
    )

    student_level_id: Mapped[int | None] = mapped_column(
        ForeignKey('student_levels.id'),
        nullable=True
    )

    student_level = relationship(
        'StudentLevel',
        back_populates='users'
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True
    )

    password_hash: Mapped[str] = mapped_column(
        String(255)
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    is_anonymous: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC)
    )

    projects = relationship(
        'ResearchProject',
        back_populates='owner'
    )