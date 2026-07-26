from dataclasses import dataclass


@dataclass(frozen=True)
class ValidationErrorFieldVO:
    field: str
    message: str
