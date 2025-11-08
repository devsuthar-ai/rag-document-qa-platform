import streamlit as st
import requests

st.set_page_config(page_title="RAG Q&A Platform", page_icon="🤖", layout="wide")

st.title("🤖 RAG Document Q&A Platform")
st.markdown("---")

BACKEND_URL = "http://localhost:8000"

tab1, tab2 = st.tabs(["📤 Upload", "💬 Query"])

with tab1:
    st.header("Upload Documents")
    uploaded_file = st.file_uploader("Choose file", type=['txt', 'pdf', 'docx'])
    if uploaded_file and st.button("Upload"):
        files = {"file": uploaded_file.getvalue()}
        response = requests.post(f"{BACKEND_URL}/api/documents/upload", files=files)
        st.success(f"✅ Uploaded: {response.json()}")

with tab2:
    st.header("Ask Questions")
    query = st.text_input("Your question:")
    if st.button("Search") and query:
        response = requests.post(
            f"{BACKEND_URL}/api/query",
            json={"query": query, "top_k": 5}
        )
        result = response.json()
        st.markdown("### Answer")
        st.info(result["answer"])
        st.metric("Confidence", f"{result['confidence']*100:.1f}%")
