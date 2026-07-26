from abc import ABC, abstractmethod

from typing_extensions import List

from documents.domain.entities.chat_session_entity import MessageEntity


class IVectorStoreManager(ABC):
    @abstractmethod
    def ingest_document(self, path: str):
        """Ingest a document into the vector store."""
        raise NotImplementedError

    @abstractmethod
    def query_to_documents(self, chat_history: List[MessageEntity]) -> str:
        """Query to the documents"""
        raise NotImplementedError
