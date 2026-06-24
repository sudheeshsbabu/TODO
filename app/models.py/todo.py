from datetime import datetime, timezone
from typing import TYPE_CHECKING
from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    String,
    Text,
    false
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.priority import Priority
    from app.models.todo_status import TodoStatus

def utcnow() -> datetime:
    """Returns the current UTC time."""
    return datetime.now(timezone.utc)

class Todo(Base):
    __tablename__ = "todos"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    due_date: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        index=True
    )
    is_completed: Mapped[bool] = mapped_column(
        Boolean, 
        nullable=False, 
        default=false()
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        nullable=False, 
        default=utcnow
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        nullable=False, 
        default=utcnow, 
        onupdate=utcnow
    )
    priority_id: Mapped[int] = mapped_column(
        ForeignKey("priorities.id",  ondelete="RESTRICT"), 
        nullable=True,
        index=True
    )
    priority: Mapped["Priority"] = relationship(
        "Priority", 
        back_populates="todos",
        lazy="selectin"
    )
    status_id: Mapped[int] = mapped_column(
        ForeignKey("todo_statuses.id",  ondelete="RESTRICT"), 
        nullable=True,
        index=True
    )
    status: Mapped["TodoStatus"] = relationship(
        "TodoStatus", 
        back_populates="todo_statuses",
        lazy="selectin"
    )
