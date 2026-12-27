import os
import certifi
from langchain_core.language_models import BaseChatModel
from dotenv import load_dotenv 
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama


def get_llm() -> BaseChatModel:
    
    os.environ["SSL_CERT_FILE"] = certifi.where()
    load_dotenv()

    env = os.getenv("ENV")
    OPEN_API_KEY = os.getenv("OPEN_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

    if env == "local":
        return ChatOllama(model="mistral:latest")

    elif env == "cloud":
        return ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0,
            api_key=os.getenv("GROQ_API_KEY")
        )

    raise ValueError("Unsupported provider")
