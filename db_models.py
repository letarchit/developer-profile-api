from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Developer(Base):
    __tablename__ = "developers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String)
    age: Mapped[int] = mapped_column()
    experience: Mapped[int] = mapped_column()
    email: Mapped[str] = mapped_column(String(255), nullable=True)
