from collections.abc import Mapping
from datetime import datetime
from typing import Any, Optional
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.todo import Todo

class TodoRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_all(self) -> list[Todo]:
        """List all todos."""
        statement = select(Todo).options(
            selectinload(Todo.priority),
            selectinload(Todo.status)
        ).order_by(
            Todo.due_date.asc().nulls_last(),
            Todo.created_at.desc()
        )
        return list(self._session.execute(statement).scalars().all())
    
    def get_by_id(self, todo_id: int) -> Todo | None:
        """Get a todo by its ID."""
        statement = select(Todo).options(
            selectinload(Todo.priority),
            selectinload(Todo.status)
        ).where(Todo.id == todo_id)
        return self._session.execute(statement).scalar_one_or_none()
    
    def create(self, title: str, description: Optional[str], due_date: Optional[datetime], priority_id: int, status_id: int) -> Todo:
        """Create a new todo."""
        todo = Todo(
            title=title,
            description=description,
            due_date=due_date,
            priority_id=priority_id,
            status_id=status_id
        )
        self._session.add(todo)
        self._session.commit()
        self._session.refresh(todo)
        return todo

    def update(
        self,
        todo: Todo,
        changes: Mapping[str, Any]
    ) -> Todo:
        """Update an existing todo."""
        for key, value in changes.items():
            setattr(todo, key, value)
        self._session.commit()
        self._session.refresh(todo)
        return todo
    
    def delete(self, todo: Todo) -> None:
        """Delete a todo."""
        self._session.delete(todo)
        self._session.commit()
