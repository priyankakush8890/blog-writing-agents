
import os

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
# -----------------------------
# Folder containing PDFs
# -----------------------------
DATA_PATH = "knowledge_base"

# -----------------------------
# Folder where FAISS index will be stored
# -----------------------------
DB_PATH = "vector_store/faiss_index"


def create_vector_db():

    print("Loading PDF documents...")

    loader = PyPDFDirectoryLoader(DATA_PATH)
    documents = loader.load()

    print(f"Loaded {len(documents)} pages.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks.")

    print("Loading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Creating FAISS vector database...")

    vector_db = FAISS.from_documents(
        chunks,
        embeddings
    )

    vector_db.save_local(DB_PATH)

    print("Vector database created successfully!")


if __name__ == "__main__":
    create_vector_db()