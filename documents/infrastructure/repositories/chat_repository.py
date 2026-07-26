import sqlite3
from contextlib import contextmanager
from config import settings
from documents.application.ports.i_chat_repository import IChatRepository
from documents.domain.entities.chat_session_entity import ChatSessionEntity, MessageEntity
from documents.domain.exceptions.exceptions import ChatNotFoundError

class ChatRepository(IChatRepository):
    def __init__(self):
        self._ensure_database_schema()

    @contextmanager
    def db_session(self):
        connection = sqlite3.connect(settings.DB_CHAT_DIR)
        try:
            yield connection
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            connection.close()

    def _ensure_database_schema(self):
        with self.db_session() as connection:
            cursor = connection.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role TEXT NOT NULL,
                    message TEXT NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    session_id INTEGER NOT NULL,
                    FOREIGN KEY (session_id) REFERENCES chat_sessions(session_id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL
                )
            """)
            connection.commit()

    def save_chat(self, chat_history: list[MessageEntity], name: str) -> ChatSessionEntity:
        with self.db_session() as connection:
            cursor = connection.cursor()
            cursor.execute("INSERT INTO chat_sessions (name) VALUES (?)", (name,))
            session_id = cursor.lastrowid

            for message in chat_history:
                cursor.execute("INSERT INTO chat_messages (role, message, session_id) VALUES (?, ?, ?)",
                               (message.role, message.message, session_id))
            connection.commit()
            return ChatSessionEntity(id=session_id, name=name, messages=chat_history)


    def get_chat(self, chat_id: int) -> ChatSessionEntity:
        with self.db_session() as connection:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM chat_sessions WHERE id = ?", (chat_id,))
            row = cursor.fetchone()
            if row is None:
                raise ChatNotFoundError(chat_id)

            messages: list[MessageEntity] = []
            cursor.execute("SELECT * FROM chat_messages WHERE session_id = ?", (chat_id,))
            for message_row in cursor.fetchall():
                messages.append(MessageEntity(id=message_row[0], role=message_row[1], message=message_row[2], session_id=message_row[3], timestamp=message_row[4]))
            return ChatSessionEntity(id=row[0], name=row[1], messages=messages)
