from config import settings
from documents.application.ports.i_vector_store_manager import IVectorStoreManager
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.agents.middleware import dynamic_prompt
from langchain.agents import create_agent
from documents.domain.entities.chat_session_entity import MessageEntity

class VectorStoreManagerService(IVectorStoreManager):
    def ingest_document(self, path: str):
        print(f"Ingesting document from {path}")
        loader = PyPDFLoader(path)
        pages = loader.load()

        text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=settings.CHUNK_SIZE,
                chunk_overlap=settings.CHUNK_OVERLAP
            )

        chunks = text_splitter.split_documents(pages)

        vector_store = settings.get_vector_db()
        vector_store.add_documents(chunks)
        print(f"Added {len(chunks)} chunks to the vector store")

    def query_to_documents(self, chat_history: list[MessageEntity]) -> str:
            vector_store = settings.get_vector_db()
            retriever = vector_store.as_retriever(search_kwargs={"k": 3})

            @dynamic_prompt
            def prompt_with_context(request) -> str:
                last_query = request.state["messages"][-1].content

                retriever_docs = retriever.invoke(last_query)
                context = "\n\n".join([doc.page_content for doc in retriever_docs])

                return settings.SYSTEM_PROMPT.format(context=context)

            agent = create_agent(settings.LLM, middleware=[prompt_with_context])


            formatted_messages = [(msg.role, msg.message) for msg in chat_history]


            result = agent.invoke({"messages": formatted_messages})


            return result["messages"][-1].content
