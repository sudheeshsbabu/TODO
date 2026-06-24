from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import (
    DuplicateResourceError,
    ResourceNotFoundError,
    ResourceInUseError,
)
from app.models.todo_status import TodoStatus
from app.repositories.todo_status_repository import TodoStatusRepository
from app.schemas.todo_status import TodoStatusCreate, TodoStatusUpdate

class TodoStatusService:
    def __init__(
        self, 
        session: Session, 
        todo_status_repository: TodoStatusRepository
    ) -> None:
        self._session = session
        self._repository = todo_status_repository

    def list_statuses(self) -> list[TodoStatus]:
        return self._repository.list_all()
    
    def get_status(self, todo_status_id: int) -> TodoStatus:
        todo_status = self._repository.get_by_id(todo_status_id)
        if not todo_status:
            raise ResourceNotFoundError("TodoStatus", todo_status_id)
        return todo_status
    
    def create_status(
        self, 
        todo_status_create: TodoStatusCreate
    ) -> TodoStatus:
        existing_status = self._repository.get_by_name(todo_status_create.name)
        if existing_status:
            raise DuplicateResourceError("TodoStatus", "name", todo_status_create.name)
        
        try:
            todo_status = self._repository.create(
                name=todo_status_create.name
            )
            self._session.flush()
            return todo_status
        except IntegrityError as e:
            self._session.rollback()
            raise DuplicateResourceError("TodoStatus", "name", todo_status_create.name) from e
        
    def update_status(
        self, todo_status_id: int, 
        todo_status_update: TodoStatusUpdate
    ) -> TodoStatus:
        todo_status = self.get_status(todo_status_id)
        changes = todo_status_update.model_dump(exclude_unset=True)
        if not changes:
            return todo_status
        
        new_name = changes.get("name")
        if new_name is not None:
            existing_status = self._repository.get_by_name(new_name)
            if existing_status and existing_status.id != todo_status_id:
                raise DuplicateResourceError("TodoStatus", "name", new_name)
            
        try:
            updated_status = self._repository.update(todo_status, changes)
            self._session.flush()
            return updated_status
        except IntegrityError as e:
            self._session.rollback()
            raise DuplicateResourceError("TodoStatus", "name", new_name) from e
        
    def delete_status(self, todo_status_id: int) -> None:
        todo_status = self.get_status(todo_status_id)
        if todo_status:
            if todo_status.todos:
                raise ResourceInUseError("TodoStatus", todo_status_id, "todos")
        
            self._repository.delete(todo_status)
            self._session.flush()
