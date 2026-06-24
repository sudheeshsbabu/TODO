from collections.abc import Mapping
from typing import Any, Optional
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.priority import Priority

class PriorityRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_all(self) -> list[Priority]:
        """List all priorities."""
        statement = select(Priority).order_by(
            Priority.sort_order,
            Priority.name
        )
        return list(self._session.execute(statement).scalars().all())
    
    def get_by_id(self, priority_id: int) -> Priority | None:
        """Get a priority by its ID."""
        return self._session.get(Priority, priority_id)
    
    def get_by_name(self, name: str) -> Priority | None:
        """Get a priority by its name."""
        statement = select(Priority).where(Priority.name == name)
        return self._session.execute(statement).scalar_one_or_none()
    
    def create(self, name: str, sort_order: int) -> Priority:
        """Create a new priority."""
        priority = Priority(name=name, sort_order=sort_order)
        self._session.add(priority)
        self._session.commit()
        self._session.refresh(priority)
        return priority

    def update(
        self,
        priority: Priority,
        changes: Mapping[str, Any]
    ) -> Priority:
        """Update an existing priority."""
        for key, value in changes.items():
            setattr(priority, key, value)
        self._session.commit()
        self._session.refresh(priority)
        return priority
    
    def delete(self, priority: Priority) -> None:
        """Delete a priority."""
        self._session.delete(priority)
        self._session.commit()