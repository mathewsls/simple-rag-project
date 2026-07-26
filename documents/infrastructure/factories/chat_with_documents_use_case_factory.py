
from documents.application.use_cases.chat_with_documents_use_case import ChatWithDocumentsUseCase
from documents.infrastructure.repositories.chat_repository import ChatRepository
from documents.infrastructure.services.vector_store_manager_service import VectorStoreManagerService


def build_chat_with_documents_use_case() -> ChatWithDocumentsUseCase:
    return ChatWithDocumentsUseCase(
        vector_store_manager=VectorStoreManagerService(),
        chat_repository=ChatRepository()
    )
