import os

import requests
import streamlit as st


API_URL = os.getenv("API_URL", "http://localhost:8000/api")

st.title("AI Document Research Assistant")
st.caption("Upload a document, ask questions, get cited answers")

st.header("1. Upload Document")
title = st.text_input("Document Title")
content = st.text_area("Paste Document Content", height=200)

if st.button("Upload & Process"):
    response = requests.post(
        f"{API_URL}/documents/",
        json={
            "title": title,
            "content": content,
            "metadata": {},
        },
        timeout=30,
    )
    if response.status_code == 201:
        st.session_state.doc_id = response.json()["id"]
        st.success(f"Document uploaded! ID: {st.session_state.doc_id}")
    else:
        st.error(response.text)

st.header("2. Ask a Question")
question = st.text_input("Your Question")

if st.button("Ask") and hasattr(st.session_state, "doc_id"):
    response = requests.post(
        f"{API_URL}/queries/",
        json={
            "document": st.session_state.doc_id,
            "question": question,
        },
        timeout=60,
    )
    if response.status_code == 201:
        data = response.json()
        st.subheader("Answer")
        st.write(data["answer"])
        st.subheader("Sources")
        for i, source in enumerate(data["sources"], 1):
            st.caption(f"[{i}] {source}...")
    else:
        st.error(response.text)
