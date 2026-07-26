from documents.application.ports.i_chat_repository import IChatRepository
from documents.application.ports.i_vector_store_manager import IVectorStoreManager
from documents.domain.entities.chat_session_entity import ChatSessionEntity, MessageEntity


class ChatWithDocumentsUseCase:
    def __init__(self, vector_store_manager: IVectorStoreManager, chat_repository: IChatRepository):
        self._vector_store_manager = vector_store_manager
        self._chat_repository = chat_repository
        self.session_id = None

    def upload_document(self, path: str) -> str:
        self._vector_store_manager.ingest_document(path)
        return "Document uploaded successfully."

    def set_session_id(self, session_id: int):
        self.session_id = session_id

    def send_message_to_document(self, message: str) -> MessageEntity:
        if self.session_id is None:
            self.create_chat_session(message[:20])
        message_entity = MessageEntity(message=message, role="user", session_id=self.session_id)
        chat = self._chat_repository.get_chat(self.session_id)
        chat.messages.append(message_entity)
        self._chat_repository.save_chat(chat.messages, chat.name)
        ia_message = self._vector_store_manager.query_to_documents(chat.messages)
        ia_message_entity = MessageEntity(message=ia_message, role="ia", session_id=self.session_id)
        chat.messages.append(ia_message_entity)
        self._chat_repository.save_chat(chat.messages, chat.name)
        return ia_message_entity


    def create_chat_session(self, name: str) -> ChatSessionEntity:
        chat = self._chat_repository.save_chat([], name)
        self.session_id = chat.id
        return chat
