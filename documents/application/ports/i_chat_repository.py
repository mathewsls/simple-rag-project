from abc import ABC, abstractmethod
from documents.domain.entities.chat_session_entity import ChatSessionEntity, MessageEntity


class IChatRepository(ABC):
    @abstractmethod
    def save_chat(self, chat_history: list[MessageEntity], name: str) -> ChatSessionEntity:
        """Save the chat history."""
        raise NotImplementedError

    @abstractmethod
    def get_chat(self, chat_id: int) -> ChatSessionEntity:
        """Get the chat history."""
        raise NotImplementedError
