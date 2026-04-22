import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from api.models import Document


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def sample_document(db):
    return Document.objects.create(
        title="Test Document",
        content=(
            "Machine learning is a subset of AI. "
            "It enables computers to learn from data."
        ),
        metadata={"source": "test"},
    )


@pytest.mark.django_db
def test_create_document(api_client):
    url = reverse("document-list")
    data = {
        "title": "AI Research Paper",
        "content": "This paper discusses transformers.",
        "metadata": {"author": "test"},
    }
    response = api_client.post(url, data, format="json")
    assert response.status_code == 201
    assert response.data["is_processed"] is False


@pytest.mark.django_db
def test_create_query(api_client, sample_document):
    url = reverse("query-list")
    data = {
        "document": sample_document.id,
        "question": "What is machine learning?",
    }
    response = api_client.post(url, data, format="json")
    assert response.status_code == 201


@pytest.mark.django_db
def test_document_list(api_client, sample_document):
    url = reverse("document-list")
    response = api_client.get(url)
    assert response.status_code == 200
    assert len(response.data) == 1
