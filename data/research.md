# create a project

## add dependencies
- Created a module `llm.py`

```python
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
```

## create a notebooks folder
- Created `experiments.ipynb`
- Created a simple `langgraph` with one node `ask_llm`
    - state: `MessagesState`
- Created an entry point & finish point to same node & then compiled
- Invoked a langgraph with Human Message: `What is capital of France`
- Capturing the response of this invoke and printing back the response