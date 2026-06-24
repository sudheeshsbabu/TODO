from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict, field_validator

from app.schemas.priority import PriorityResponse
from app.schemas.todo_status import TodoStatusResponse

class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255, description="Title of the todo")
    description: str | None = Field(default=None, description="Description of the todo")
    due_date: datetime | None = Field(default=None, description="Due date of the todo")
    priority_id: int | None = Field(gt=0, description="ID of the priority")
    status_id: int | None = Field(gt=0, description="ID of the todo status")

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty(cls, value: str) -> str:
        """Validator to ensure the title is not empty."""
        if not value.strip():
            raise ValueError("Title must not be empty")
        return value
    
class TodoUpdate(TodoCreate):
    pass

class TodoResponse(TodoCreate):
    """Schema for todo response."""
    
    model_config = ConfigDict(from_attributes=True)
    id: int = Field(description="ID of the todo")
    created_at: datetime = Field(description="Creation timestamp of the todo")
    updated_at: datetime = Field(description="Last update timestamp of the todo")
    is_completed: bool = Field(description="Completion status of the todo")
    priority: PriorityResponse | None = Field(default=None, description="Priority of the todo")
    status: TodoStatusResponse | None = Field(default=None, description="Status of the todo")
