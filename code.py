import streamlit as st
import fitz  # PyMuPDF
import os

st.set_page_config(page_title="PDF Text Extractor", layout="wide")

st.title("📄 PDF Text Extractor")
st.write("Upload a PDF file and extract text page by page.")

uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file is not None:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    doc = fitz.open("temp.pdf")

    st.success(f"✅ Total Pages: {doc.page_count}")

    for i in range(doc.page_count):
        page = doc.load_page(i)
        text = page.get_text()

        st.subheader(f"Page {i+1}")
        st.write(text)

    os.remove("temp.pdf")
