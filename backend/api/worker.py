from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

from .models import Document


VECTOR_STORES = {}


def process_document(document_id):
    """Async worker: chunk + embed document."""
    doc = Document.objects.get(id=document_id)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    chunks = splitter.split_text(doc.content)

    embeddings = OpenAIEmbeddings()
    vector_store = FAISS.from_texts(
        chunks,
        embeddings,
        metadatas=[
            {
                "doc_id": document_id,
                "chunk": i,
            }
            for i in range(len(chunks))
        ],
    )

    VECTOR_STORES[document_id] = vector_store

    doc.is_processed = True
    doc.metadata["chunk_count"] = len(chunks)
    doc.save()

    return f"Processed {len(chunks)} chunks"
