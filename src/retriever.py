from langchain_chroma import Chroma
from src.embedding import load_embeddings_model

DB_PATH = "db"

def load_vectore_store():
    """
    load and exsisting chroma vectore database
    """
    embedding_model = load_embeddings_model()
    
    vectore_db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding_model
    )
    return vectore_db

def retrieve_documents(query,k=1):
    """
    Retrieve the top-k relevant document chunks.

    """
    vectore_db = load_vectore_store()
    
    documents = vectore_db.similarity_search(
        query=query,
        k=k
    )
    return documents

if __name__ == "__main__":
    
    query = input("Enter your question:")
    
    results = retrieve_documents(query)
    
    print("\n"+"="*70)
    
    print(f"top{len(results)}Retrieved Chunks")
    
    print("="*70)
    
    for i,doc in enumerate(results,start=1):
        
        print(f"\nChunk{i}")
        
        print("-"*70) 
        
        print(doc.page_content)
        
        print("\nSource:",doc.metadata.get("source"))
        
        print("page:",doc.metadata.get("page"))
     
        
        
        
        
        
        
       
        
        
        
        
        