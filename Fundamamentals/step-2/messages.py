from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from typing import TypedDict,List
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
from langchain_core.messages import SystemMessage, HumanMessage
load_dotenv()




    

if "GROQ_API_KEY" in os.environ:
    print("Groq key loaded successfully")
else:
    print("Groq key NOT found")

llm = ChatGroq(
    model="qwen/qwen3-32b",
    temperature=0
)

llm.invoke([HumanMessage(content="I want know about meaning of water")]).content