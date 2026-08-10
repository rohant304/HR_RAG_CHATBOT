from langchain_community.document_loaders import PyPDFDirectoryLoader

def load_documents(data_path: str="data"):
    """
    load all pdf documents from dict
    
    Args:
    data_path(str): path to the folder containing pdf files
    
    Returns
    list:List of langchain documents
    

    """
    loader = PyPDFDirectoryLoader(data_path)
    documents = loader.load()
    
    print(f"Loaded{len(documents)}pages from pdf documents")
    return documents

# test the loader
if __name__ == "__main__":
    docs = load_documents()
    
    print("-"*50)
    print(f"Total pages loaded:{len(docs)}")
    print("-"*50)
  
    print("\nsample content:\n")
    print(docs[0].page_content[:500])
    print("\nMetaData:\n")
    print(docs[0].metadata) 
    
   
    
    
    