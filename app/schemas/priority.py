from pydantic import BaseModel, Field, ConfigDict, field_validator

class PriorityBase(BaseModel):
    """Base schema for priority."""

    name: str = Field(min_length=1, max_length=50, description="Name of the priority")
    sort_order: int = Field(ge=0, description="Sort order of the priority")

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, value: str) -> str:
        """Validator to ensure the name is not empty."""
        if not value.strip():
            raise ValueError("Name must not be empty")
        return value.strip().lower()
    
class PriorityCreate(PriorityBase):
    pass

class PriorityUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=50)
    sort_order: int | None = Field(default=None, ge=0)

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, value: str | None) -> str | None:
        if value is None:
            return None
        if not value.strip():
            raise ValueError("Name must not be empty")
        return value.strip().lower()

class PriorityResponse(PriorityBase):
    """Schema for priority response."""
    
    model_config = ConfigDict(from_attributes=True)
    id: int = Field(description="ID of the priority")
