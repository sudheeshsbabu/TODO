from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from backend.app.models.todo import Todo

class TodoStatus(Base):
    __tablename__ = "todo_statuses"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(
        String(100), 
        nullable=False,
        unqiue=True,
        index=True
    )
    todos: Mapped[list["Todo"]] = relationship(
        "Todo",
        back_populates="status",
        lazy="selectin"
    )
