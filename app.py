import streamlit as st

from src.rag_pipeline import generate_answer

# page confirmation
st.set_page_config(
    page_title = " HR RAG Chatbot",
    layout = "wide"
)

st.title("Enterprise HR RAG Chatbot") 

st.write("""
Ask any question related to the HR policies.
            
  """)

question = st.text_input(
    "Enter the Question",
    placeholder="Type Your Question here..."
    
)
if st.button("Get Answer"):
    if question.strip()=="":
        
        st.warning("please enter a Question")
    else:
        with st.spinner("Searching documents and generating the ans.."):
            
         answer,documents = generate_answer(question)
        st.subheader("Answer")
        st.write(answer)
    
        st.subheader("Source Documents")
    
        for i, doc in enumerate(documents,start=1):
        
         st.write(f"Document{i}")
        
         st.write(f"Source:{doc.metadata.get('source')}")
        
         st.write(f"page:{doc.metadata.get('page')}")
        
         st.write(doc.page_content)
        
         st.write("-"*80)
        
        
