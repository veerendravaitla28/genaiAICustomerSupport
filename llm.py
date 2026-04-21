from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.language_models import BaseChatModel
from dotenv import load_dotenv
import os

load_dotenv()

def get_llm(model: str) -> BaseChatModel:
    return ChatGoogleGenerativeAI(
        model=model,
        vertexai=True,
        project=os.getenv("GOOGLE_CLOUD_PROJECT"),
    )
