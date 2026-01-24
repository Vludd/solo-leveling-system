from sqlalchemy import Integer, VARCHAR
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.database.mixins import BaseMixin


class Skill(Base, BaseMixin):
    __tablename__ = "skills"
    
    code: Mapped[str] = mapped_column(
        VARCHAR(32),
        nullable=False,
        unique=True,
        index=True
    )
    
    name: Mapped[str] = mapped_column(
        VARCHAR(32),
        nullable=False
    )
    
    max_level: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=100
    )
