import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from fastapi import FastAPI
from langserve import add_routes
import streamlit as st
import uvicorn
from langchain_ollama import OllamaLLM
load_dotenv()

os.environ["OPEN_API_KEY"] = os.getenv("OPEN_API_KEY")
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT")
os.environ["LANGCHAIN_TRACING_V2"] = "true"

app = FastAPI(
    title = "Langchain Server",
    version = "1.0",
    description="A simple API server"
)


model = ChatOpenAI()
llm = OllamaLLM(model="qwen3")

prompt1 = ChatPromptTemplate.from_template("Write Me An Essay About {topic} with 50 words")
prompt2 = ChatPromptTemplate.from_template("Write Me A Pem about {topic} with 50 words")

add_routes(
    app,
    prompt1 | model,
    path="/essay"
)

add_routes(
    app,
    prompt2 | llm,
    path="/poem"
)

if __name__ == "__main__":
    uvicorn.run(app,host="localhost",port=8000)


