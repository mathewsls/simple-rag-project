from documents.domain.value_objects.validation_error_field_vo import ValidationErrorFieldVO

class ValidationError(Exception):
    def __init__(self, errors: list[ValidationErrorFieldVO]):
        self.errors = errors
        message = {e.field: e.message for e in errors}
        super().__init__(message)



class ChatNotFoundError(Exception):
    def __init__(self, chat_id: int):
        self.chat_id = chat_id
        super().__init__(f"Chat session with id {chat_id} not found")
