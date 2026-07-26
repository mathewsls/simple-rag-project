import os
from typing import Any
from dotenv import load_dotenv
from pathlib import Path
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
import sqlite3

load_dotenv()



# VARIABLES DE ENTORNO
API_KEY = os.getenv("API_KEY")
API_BASE = os.getenv("API_BASE")
MODEL_NAME = os.getenv("MODEL_NAME")

# --- RUTAS BASE ---
BASE_DIR = Path(__file__).resolve().parent.parent
DB_VECTOR_DIR = BASE_DIR / "vector_db"
DB_CHAT_DIR = BASE_DIR / "data" / "chats.db"

# --- LLM ---
LLM = ChatOpenAI(
    model=MODEL_NAME,
    openai_api_key=API_KEY,
    openai_api_base=API_BASE,
)

EMBEDDINGS = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# TEXT SPLITTER CONFIG
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# PROMPT
SYSTEM_PROMPT = (
    "Eres un asistente experto encargado de responder preguntas utilizando exclusivamente "
    "el contexto proporcionado a continuación. Si no sabes la respuesta, di que no la sabes.\n\n"
    "Contexto:\n{context}"
)

TEMPLATE_PROMPT = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        ("human", "{input}"),
    ]
)

# VECTOR DATABASE CONFIGURATION

def get_vector_db(persist: bool = True) -> Any:
    persist_dir = str(DB_VECTOR_DIR) if persist else None

    return Chroma(
        persist_directory=persist_dir,
        embedding_function=EMBEDDINGS,
    )
