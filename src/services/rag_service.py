from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from src.core.config import settings
import os


class RAGService:
    def __init__(self):
        self.embeddings = OllamaEmbeddings(
            model=settings.EMBEDDING_MODEL,
            base_url=settings.OLLAMA_BASE_URL
        )
        self.llm = OllamaLLM(
            model=settings.OLLAMA_MODEL,
            base_url=settings.OLLAMA_BASE_URL
        )
        self.vector_store = None
        self._load_vector_store()

    def _load_vector_store(self):
        """Загрузить существующую векторную БД или создать новую"""
        if os.path.exists(settings.CHROMA_PERSIST_DIR):
            try:
                self.vector_store = FAISS.load_local(
                    settings.CHROMA_PERSIST_DIR,
                    self.embeddings,
                    allow_dangerous_deserialization=True
                )
            except:
                self.vector_store = None

    def add_documents(self, texts: list[str], metadatas: list[dict] = None):
        """Добавить документы в векторную БД"""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        docs = [Document(page_content=text) for text in texts]
        if metadatas:
            for doc, meta in zip(docs, metadatas):
                doc.metadata = meta

        splits = text_splitter.split_documents(docs)

        if self.vector_store is None:
            self.vector_store = FAISS.from_documents(splits, self.embeddings)
        else:
            self.vector_store.add_documents(splits)

        # Сохранить
        os.makedirs(settings.CHROMA_PERSIST_DIR, exist_ok=True)
        self.vector_store.save_local(settings.CHROMA_PERSIST_DIR)

        return len(splits)

    def query(self, question: str, top_k: int = 3) -> dict:
        """Выполнить RAG запрос"""
        if self.vector_store is None:
            return {
                "answer": "База знаний пуста. Сначала добавьте документы.",
                "sources": []
            }

        # Поиск релевантных документов
        docs = self.vector_store.similarity_search(question, k=top_k)

        if not docs:
            return {
                "answer": "Извините, я не нашел информации по вашему запросу.",
                "sources": []
            }

        # Формирование контекста
        context = "\n\n".join([doc.page_content for doc in docs])

        # Генерация ответа
        prompt = f"""Ты медицинский ассистент. Ответь на вопрос на основе контекста.

    Контекст:
    {context}

    Вопрос: {question}

    Ответ:"""

        answer = self.llm.invoke(prompt)
        sources = [doc.metadata.get("source", "unknown") for doc in docs]

        return {
                "answer": answer,
                "sources": sources
            }


# Singleton
rag_service = RAGService()