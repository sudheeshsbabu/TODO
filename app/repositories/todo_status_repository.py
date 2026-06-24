from collections.abc import Mapping
from typing import Any, Optional
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.todo_status import TodoStatus

class TodoStatusRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_all(self) -> list[TodoStatus]:
        """List all todo statuses."""
        statement = select(TodoStatus).order_by(
            TodoStatus.sort_order,
            TodoStatus.name
        )
        return list(self._session.execute(statement).scalars().all())
    
    def get_by_id(self, todo_status_id: int) -> TodoStatus | None:
        """Get a todo status by its ID."""
        return self._session.get(TodoStatus, todo_status_id)
    
    def get_by_name(self, name: str) -> TodoStatus | None:
        """Get a todo status by its name."""
        statement = select(TodoStatus).where(TodoStatus.name == name)
        return self._session.execute(statement).scalar_one_or_none()
    
    def create(self, name: str) -> TodoStatus:
        """Create a new todo status."""
        todo_status = TodoStatus(name=name)
        self._session.add(todo_status)
        self._session.commit()
        self._session.refresh(todo_status)
        return todo_status

    def update(
        self,
        todo_status: TodoStatus,
        changes: Mapping[str, Any]
    ) -> TodoStatus:
        """Update an existing todo status."""
        for key, value in changes.items():
            setattr(todo_status, key, value)
        self._session.commit()
        self._session.refresh(todo_status)
        return todo_status

    def delete(self, todo_status: TodoStatus) -> None:
        """Delete a todo status."""
        self._session.delete(todo_status)
        self._session.commit()