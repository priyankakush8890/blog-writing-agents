from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

DB_PATH = "vector_store/faiss_index"

retriever = None


def get_retriever():
    global retriever

    if retriever is None:
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        vector_db = FAISS.load_local(
            DB_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )

        retriever = vector_db.as_retriever(
            search_kwargs={"k": 2}
        )

    return retriever


def retrieve_documents(query: str):
    docs = get_retriever().invoke(query)

    context = ""

    for i, doc in enumerate(docs, start=1):
        context += f"\n\n========== Document {i} ==========\n"
        context += doc.page_content

    return context