from langchain_chroma import Chroma

from src.loader import load_documents
from src.splitter import split_documents
from src.embedding import load_embeddings_model


DB_PATH = "db"
def create_vectore_store():
    """
    create and saved the chroma vectore database
    
    """
    print("Loaded documents....")
    documents = load_documents()
    print("Splitting Documents...")
    chunks = split_documents(documents)
    print("loading the embeded_model")
    embedding_model = load_embeddings_model()
    
    
    print("creating chroma vector database")
    vectors_db = Chroma.from_documents(
        documents = chunks,
        embedding= embedding_model,
        persist_directory=DB_PATH
    
    )
    print("vector database created succesfully")
    return vectors_db

if __name__ == "__main__":
    create_vectore_store() 