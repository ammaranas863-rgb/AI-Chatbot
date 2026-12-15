import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM

st.title("AMR's AI Chatbot 🤖")

st.write("Welcome! Ask me anything.")

user_input = st.text_input("Enter your question:")

if user_input:
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful AI assistant."),
        ("user", "{question}")
    ])

    llm = OllamaLLM(model="llama2")

    chain = prompt | llm | StrOutputParser()

    with st.spinner("AI is thinking..."):
        response = chain.invoke({"question": user_input})

    st.write(response)