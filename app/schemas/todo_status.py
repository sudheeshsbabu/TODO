from pydantic import BaseModel, Field, ConfigDict, field_validator

class TodoStatusBase(BaseModel):
    """Base schema for todo status."""

    name: str = Field(min_length=1, max_length=50, description="Name of the Status")

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, value: str) -> str:
        """Validator to ensure the name is not empty."""
        if not value.strip():
            raise ValueError("Name must not be empty")
        return value.strip().lower()
    
class TodoStatusCreate(TodoStatusBase):
    pass

class TodoStatusUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=50)

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, value: str | None) -> str | None:
        if value is None:
            return None
        if not value.strip():
            raise ValueError("Name must not be empty")
        return value.strip().lower()

class TodoStatusResponse(TodoStatusBase):
    """Schema for todo status response."""
    
    model_config = ConfigDict(from_attributes=True)
    id: int = Field(description="ID of the todo status")
