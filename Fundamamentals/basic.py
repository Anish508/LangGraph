from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from typing import TypedDict,List
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
load_dotenv()




    

if "GROQ_API_KEY" in os.environ:
    print("Groq key loaded successfully")
else:
    print("Groq key NOT found")

llm = ChatGroq(
    model="qwen/qwen3-32b",
    temperature=0
)

class graph_schema(TypedDict):
    name: str
    message : str

def welcome(state: graph_schema)-> graph_schema:
    curr_name = state['name']
    curr_msg = state["message"]

    response = llm.invoke(f"My name is {curr_name}. {curr_msg}").content

    state["message"] = f"Message was {curr_msg}. Here is the response msg: {response}"

    return state
""" **creating a state graph ** """
graph = StateGraph(graph_schema)
graph.add_node('welcome', welcome)

graph.add_edge(START, 'welcome')
graph.add_edge( 'welcome', END )

""" compile graph """
first_graph = graph.compile()

""" Image(first_graph.get_graph().draw_mermaid_png()) """

result = first_graph.invoke({"name": "Anish", "message":"how are you"})
print(result)

print(first_graph.get_graph().draw_mermaid())
""" messages = [
    ("system","You are a helpful assistant that translates English to French. Translate the user sentence.."),
    ("human","I love water.")
]

ai_msg = llm.invoke(messages).content

print(ai_msg.content) """