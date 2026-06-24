class ApplicationError(Exception):
    """Base class for application-specific exceptions."""

class ResourceNotFoundError(ApplicationError):
    """Exception raised when a requested resource is not found."""
    def __init__(self, resource: str, resource_id: int) -> None:
        self.resource = resource
        self.resource_id = resource_id
        super().__init__(f"{resource} with ID {resource_id} not found.")

class DuplicateResourceError(ApplicationError):
    """Exception raised when a duplicate resource is encountered."""
    def __init__(self, resource: str, field: str, value: str) -> None:
        self.resource = resource
        self.field = field
        self.value = value
        super().__init__(f"{resource} with {field} '{value}' already exists.")

class ResourceInUseError(ApplicationError):
    """Exception raised when a resource is in use and cannot be deleted."""
    def __init__(self, resource: str, resource_id: int) -> None:
        self.resource = resource
        self.resource_id = resource_id
        super().__init__(f"{resource} with ID {resource_id} is currently in use.")