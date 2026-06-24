from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import (
    DuplicateResourceError,
    ResourceNotFoundError,
    ResourceInUseError,
)
from app.models.priority import Priority
from app.repositories.priority_repository import PriorityRepository
from app.schemas.priority import PriorityCreate, PriorityUpdate

class PriorityService:
    def __init__(
        self, 
        session: Session, 
        priority_repository: PriorityRepository
    ) -> None:
        self._session = session
        self._repository = priority_repository

    def list_priorities(self) -> list[Priority]:
        return self._repository.list_all()
    
    def get_priority(self, priority_id: int) -> Priority:
        priority = self._repository.get_by_id(priority_id)
        if not priority:
            raise ResourceNotFoundError("Priority", priority_id)
        return priority
    
    def create_priority(self, priority_create: PriorityCreate) -> Priority:
        existing_priority = self._repository.get_by_name(priority_create.name)
        if existing_priority:
            raise DuplicateResourceError("Priority", "name", priority_create.name)
        
        try:
            priority = self._repository.create(
                name=priority_create.name,
                sort_order=priority_create.sort_order
            )
            self._session.commit()
            return priority
        except IntegrityError as e:
            self._session.rollback()
            raise DuplicateResourceError("Priority", "name", priority_create.name) from e
        
    def update_priority(self, priority_id: int, priority_update: PriorityUpdate) -> Priority:
        priority = self.get_priority(priority_id)
        changes = priority_update.model_dump(exclude_unset=True)
        if not changes:
            return priority
        
        new_name = changes.get("name")
        if new_name is not None:
            existing_priority = self._repository.get_by_name(new_name)
            if existing_priority and existing_priority.id != priority_id:
                raise DuplicateResourceError("Priority", "name", new_name)
            
        try:
            updated_priority = self._repository.update(priority, changes)
            self._session.flush()
            return updated_priority
        except IntegrityError as e:
            self._session.rollback()
            raise DuplicateResourceError("Priority", "name", new_name) from e
        
    def delete_priority(self, priority_id: int) -> None:
        priority = self.get_priority(priority_id)
        if priority:
            if priority.todos:
                raise ResourceInUseError("Priority", priority_id, "todos")
        
            self._repository.delete(priority)
            self._session.flush()
