
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS, Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter

def get_embedding_model(model_name):
    return HuggingFaceEmbeddings(model_name=model_name)

def get_vectorstore(db_type, documents, embedder):
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = splitter.split_documents(documents)

    if db_type == "FAISS":
        return FAISS.from_documents(docs, embedder)
    else:
        return Chroma.from_documents(docs, embedder)
