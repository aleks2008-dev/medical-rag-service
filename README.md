# 🏥 Medical RAG Service

> RAG микросервис для медицинской документации с использованием Ollama и FAISS

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green.svg)](https://fastapi.tiangolo.com)
[![Ollama](https://img.shields.io/badge/Ollama-Llama3.2-orange.svg)](https://ollama.ai)

## 🎯 Описание

RAG (Retrieval-Augmented Generation) микросервис для работы с медицинской документацией. Использует локальные LLM модели через Ollama для обеспечения приватности данных.

## ✨ Возможности

- 📄 **Индексация документов** - добавление текстовых данных в векторную БД
- 🔍 **Semantic Search** - поиск релевантной информации
- 🤖 **AI Ответы** - генерация ответов на основе контекста
- 🔒 **Локальная обработка** - все данные остаются на вашем сервере
- 🚀 **REST API** - простая интеграция с другими сервисами

## 🛠️ Технологии

- **FastAPI** - веб-фреймворк
- **LangChain** - фреймворк для работы с LLM
- **Ollama** - локальный запуск LLM моделей
- **FAISS** - векторная база данных
- **Llama 3.2** - языковая модель

## 🚀 Быстрый старт

### Требования

- Python 3.12+
- Docker (для Ollama)

### 1. Установка Ollama

```bash
# Запустите Ollama в Docker
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama

# Скачайте модели
docker exec -it ollama ollama pull llama3.2:3b-instruct-q4_0
docker exec -it ollama ollama pull nomic-embed-text
