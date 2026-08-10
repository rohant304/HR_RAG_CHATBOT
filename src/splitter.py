from langchain_text_splitters import RecursiveCharacterTextSplitter
from loader import load_documents

def split_documents(documents):
    """
    split documnets into the smaler chunks
    
    """
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size =500,
        chunk_overlap =50,
        separators = ["\n\n","\n"," ",""]
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Total chunks created:{len(chunks)}")
    return chunks


# test the spliter

if __name__ == "__main__":
    documents = load_documents()
    chunks = split_documents(documents)
    
    print("-"*50)
    print(f"Total Chunks : {len(chunks)}")
    print("-"*50)
    
    print("\nSample chunk:\n")
    print(chunks[0].page_content)
    
    print("\nMetadata:\n")
    print(chunks[0].metadata)
     
