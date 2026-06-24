from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import ResourceNotFoundError
from app.models.todo import Todo
from app.repositories.todo_repository import TodoRepository
from app.repositories.priority_repository import PriorityRepository
from app.repositories.todo_status_repository import TodoStatusRepository
from app.schemas.todo import TodoCreate, TodoUpdate

class TodoService:
    def __init__(
    
        self,
        session: Session,
        todo_repository: TodoRepository,
        priority_repository: PriorityRepository,
        todo_status_repository: TodoStatusRepository,
    ) -> None:
        self._session = session
        self._todo_repository = todo_repository
        self._priority_repository = priority_repository
        self._todo_status_repository = todo_status_repository

    def _validate_priority(self, priority_id: int) -> None:
        priority = self._priority_repository.get_by_id(priority_id)

        if priority is None:
            raise ResourceNotFoundError(
                "Priority",
                priority_id,
            )

    def _validate_status(self, status_id: int) -> None:
        todo_status = self._status_repository.get_by_id(status_id)

        if todo_status is None:
            raise ResourceNotFoundError(
                "Todo status",
                status_id,
            )

    def list_todos(self) -> list[Todo]:
        return self._todo_repository.list_all()
    
    def get_todo(self, todo_id: int) -> Todo:
        todo = self._todo_repository.get_by_id(todo_id)
        if not todo:
            raise ResourceNotFoundError("Todo", todo_id)
        return todo
    
    def create_todo(self, data: TodoCreate) -> Todo:
        self._validate_priority(data.priority_id)
        self._validate_status(data.status_id)

        try:
            todo = self._todo_repository.create(
                title=data.title,
                description=data.description,
                due_date=data.due_date,
                priority_id=data.priority_id,
                status_id=data.status_id,
            )

            self._session.commit()

            return self.get_todo(todo.id)

        except IntegrityError:
            self._session.rollback()
            raise

    def update_todo(
        self,
        todo_id: int,
        data: TodoUpdate,
    ) -> Todo:
        todo = self.get_todo(todo_id)
        changes = data.model_dump(exclude_unset=True)

        if not changes:
            return todo

        if "priority_id" in changes:
            self._validate_priority(changes["priority_id"])

        if "status_id" in changes:
            self._validate_status(changes["status_id"])

        try:
            self._todo_repository.update(todo, changes)
            self._session.commit()

            return self.get_todo(todo.id)

        except IntegrityError:
            self._session.rollback()
            raise

    def delete_todo(self, todo_id: int) -> None:
        todo = self.get_todo(todo_id)

        try:
            self._todo_repository.delete(todo)
            self._session.commit()

        except IntegrityError:
            self._session.rollback()
            raise
