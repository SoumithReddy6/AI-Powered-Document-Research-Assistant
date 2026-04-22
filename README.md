# AI-Powered Document Research Assistant

A small Django REST API for uploading document text, processing it into a FAISS vector store, and answering questions with a LangChain RAG chain. A lightweight Streamlit UI is included for local use.

## Demo

- Streamlit demo: [http://localhost:8501](http://localhost:8501)
- API root: [http://localhost:8000/api/](http://localhost:8000/api/)

## Stack

- Backend: Django, Django REST Framework
- RAG: LangChain, OpenAI API, FAISS
- Worker: RQ with Redis
- Database: PostgreSQL in Docker, SQLite by default for simple local runs
- Tests: pytest, pytest-django, responses
- Frontend: Streamlit

## Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python backend/manage.py migrate
python backend/manage.py runserver
```

The API is available at `http://localhost:8000/api/`.

Run the Streamlit frontend in another terminal:

```bash
streamlit run frontend/app.py
```

## Docker

```bash
docker compose up --build
```

Services:

- API: `http://localhost:8000/api/`
- Streamlit: `http://localhost:8501`
- PostgreSQL: `localhost:5432`
- Redis: `localhost:6379`

Set `OPENAI_API_KEY` in your shell before starting Docker if you want real embeddings and answers.

## Tests

```bash
pytest tests/ -v --tb=short
```

The test suite mocks the RQ enqueue call so API tests do not require a live Redis server.
