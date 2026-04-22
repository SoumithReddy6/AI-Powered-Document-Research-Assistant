from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

from .worker import VECTOR_STORES


PROMPT_TEMPLATE = """
Use the following context to answer the question.
Always cite which part of the document your answer comes from.
If you don't know, say "I don't have enough information."

Context: {context}
Question: {question}
Answer:
"""


def answer_question(question: str, document_id: int) -> dict:
    """RAG agent: retrieve + generate answer."""
    if document_id not in VECTOR_STORES:
        return {
            "answer": "Document not yet processed.",
            "sources": [],
        }

    vector_store = VECTOR_STORES[document_id]

    prompt = PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context", "question"],
    )

    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vector_store.as_retriever(
            search_kwargs={"k": 3},
        ),
        chain_type_kwargs={"prompt": prompt},
        return_source_documents=True,
    )

    result = qa_chain.invoke({"query": question})

    sources = [
        doc.page_content[:100]
        for doc in result["source_documents"]
    ]

    return {
        "answer": result["result"],
        "sources": sources,
    }
