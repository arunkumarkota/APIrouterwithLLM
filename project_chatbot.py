import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
load_dotenv()


os.environ["OPEN_API_KEY"] = os.getenv("OPEN_API_KEY")
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT")
os.environ["LANGCHAIN_TRACING_V2"] = "true"

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are an helpful assistan. Please resopnd to the user question"),
        ("user","Question {question}")
    ]
)

# Streamlit Framework

st.title("Langchain Demo With Open AI")
input_text = st.text_input("Search The Topic You Want")

llm = ChatOpenAI(model="gpt-3.5-turbo")
ouput_parser = StrOutputParser()

chain = prompt | llm | ouput_parser

if input_text:
    st.write(chain.invoke({'question' : input_text}))

