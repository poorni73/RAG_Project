import streamlit as st
import os
from langchain_groq import ChatGroq
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import FAISS
import time

from dotenv import load_dotenv
load_dotenv()

#load GROQ API key
groq_api_key=os.environ["GROQ_API_KEY"] 

if "vector" not in st.session_state:
    st.session_state.embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    st.session_state.loader=WebBaseLoader("https://en.wikipedia.org/wiki/Artificial_intelligence")
    st.session_state.docs=st.session_state.loader.load()
    st.session_state.text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    st.session_state.final_docs=st.session_state.text_splitter.split_documents(st.session_state.docs, st.session_state.embeddings)
    st.session_state.vectors=FAISS.from_documents(st.session_state.final_docs, st.session_state.embeddings)

st.title("Chat with GROQ API")
llm=ChatGroq(groq_api_key=groq_api_key
             ,model_name="mixtral-8x7b-32768", temperature=0.7, max_tokens=100)
prompt=ChatPromptTemplate.from_template("Answer the question based on the following context: {context} \n Question: {question}")
document_chain=create_stuff_documents_chain(prompt, llm)
retriever=st.session_state.vectors.as_retriever(search_kwargs={"k":3})
retriever_chain=create_retriever_chains(retriever, document_chain)

prompt=st.text_input("Ask a question about Artificial Intelligence")

if prompt:
    start=time.process_time()
    response=retriever_chain.invoke({"question": prompt})
    print("response time:", time.process_time()-start)
    st.write(response['answer'])

    # With a streamlit expander
    with st.expander("Document Similarity Search"):
        # Find the relevant chunks
        for i, doc in enumerate(response["context"]):
            st.write(doc.page_content)
            st.write("--------------------------------")