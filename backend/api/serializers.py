from rest_framework import serializers

from .models import Document, Query


class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = [
            "id",
            "title",
            "content",
            "metadata",
            "is_processed",
            "uploaded_at",
        ]
        read_only_fields = ["is_processed", "uploaded_at"]


class QuerySerializer(serializers.ModelSerializer):
    class Meta:
        model = Query
        fields = [
            "id",
            "document",
            "question",
            "answer",
            "sources",
            "created_at",
        ]
        read_only_fields = ["answer", "sources", "created_at"]
