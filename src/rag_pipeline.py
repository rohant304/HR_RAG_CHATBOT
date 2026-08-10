from src.retriever import retrieve_documents
from src.llm import load_llm

def generate_answer(question):
  
    """
    Genrate an answer using RAG

    """
    # RETRIVE RELEVENT DOCUMNETS
    
   
    print("Retrieving documents...")
    documents = retrieve_documents(question)

    
    # combine retrived text
    print("Creating context...")
    context = "\n\n".join(doc.page_content for doc in documents)
    
    # prompt Tampletes
    prompt = f"""
    You are an intelligent HR Assistant.

    If the answer is available in the context, answer only from the context.
    Do not write the fallback message.

    If the answer is not available in the context, reply:
    "I couldn't find this information in the HR documents."


    context:
    {context}
    
    Question:
    {question}
    
    Answer:
    
    """

    
    print("Loading LLM...")
    llm = load_llm()
    print("Generating answer...")
    response = llm(prompt)
    print("Answer generated.")

    answer = response[0]["generated_text"]

    return answer, documents
    # load the llm
    
if __name__ == "__main__":
        while True:
            question = input("\n Aska Questions(type'exit to quit):")
            
            if question.lower() == 'exit':
                print("Thank You")
                break
            answer,docs = generate_answer(question)
            
            print("\n" + "=" *70)
            print("Answer")
            print("="*70)
            
            print(answer)
            
            print("\n" + "=" *70)
            print("Source Documents")
            print("="*70)
            
            for doc in docs:
                print(f"file:{doc.metadata.get('source')}")
                print(f"page:{doc.metadata.get('page')}")
                print("-"*50) 
            
    
