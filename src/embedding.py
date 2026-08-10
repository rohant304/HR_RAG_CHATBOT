from langchain_huggingface import HuggingFaceEmbeddings
def load_embeddings_model():
    
    
    """
    load the hugging face embedding model
    
    """
    
    embedding_model = HuggingFaceEmbeddings(
        model_name = "sentence-transformers/all-MiniLM-L6-v2"
    )
    print("Embedding model laoded successfully")
    return embedding_model

# Test the embeddings model
if __name__ == "__main__":
    embedding_model = load_embeddings_model()
    
    text = "What is a Generative AI ?"
    embedding = embedding_model.embed_query(text)
    print("-"*50) 
    print(f"Embedding Dimension:{len(embedding)}")
    print("-"*50)
    
    print(embedding[:10]) # Display first 10 values 
    
    