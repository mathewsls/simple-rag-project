from dataclasses import dataclass, field
from datetime import datetime

from documents.domain.value_objects.validation_error_field_vo import ValidationErrorFieldVO
from documents.domain.exceptions.exceptions import ValidationError


@dataclass
class MessageEntity:
    role: str
    message: str
    session_id: int | None = None

    timestamp: datetime = field(default_factory=datetime.now)
    id: int | None = None

    def __post_init__(self):
        self.validate()

    def validate(self):
        errors = []
        self.validate_message(errors)
        self.validate_role(errors)
        if errors:
            raise ValidationError(errors)

    def validate_message(self, errors: list[ValidationErrorFieldVO] = []):
        if not self.message.strip():
            errors.append(ValidationErrorFieldVO(field="message", message="Message cannot be empty"))

    def validate_role(self, errors: list[ValidationErrorFieldVO] = []):
        if not self.role.strip():
            errors.append(ValidationErrorFieldVO(field="role", message="Role cannot be empty"))


@dataclass
class ChatSessionEntity:
    id: int | None
    messages: list[MessageEntity]
    name: str
