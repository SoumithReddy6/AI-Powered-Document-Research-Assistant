from django_rq import enqueue
from rest_framework import viewsets

from .agent import answer_question
from .models import Document, Query
from .serializers import DocumentSerializer, QuerySerializer
from .worker import process_document


class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

    def perform_create(self, serializer):
        doc = serializer.save()
        enqueue(process_document, doc.id)


class QueryViewSet(viewsets.ModelViewSet):
    queryset = Query.objects.all()
    serializer_class = QuerySerializer

    def perform_create(self, serializer):
        query = serializer.save()
        result = answer_question(
            query.question,
            query.document.id,
        )
        query.answer = result["answer"]
        query.sources = result["sources"]
        query.save()
