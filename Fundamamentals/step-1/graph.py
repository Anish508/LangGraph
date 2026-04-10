from schema import graph_schema
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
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
def createPost(state: graph_schema) -> graph_schema:
    state = state.model_dump()
    topic = state['topic']

    prompt = f"""
    Write a SHORT LinkedIn post about: {topic}

    Rules:
    - Max 3-4 lines
    - No explanations
    - No headings
    - No emojis
    - No <think> text
    """

    post = llm.invoke(prompt).content
    state['post'] = post.strip()

    return state

def curatePost(state: graph_schema) -> graph_schema:
    state = state.model_dump()
    post = state['post']

    prompt = f"""
    Rewrite this in a GenZ tone.

    Rules:
    - Max 3 lines
    - Keep it short and catchy
    - No explanations
    - No <think>

    Text:
    {post}
    """

    curated_post = llm.invoke(prompt).content
    state['curated_post'] = curated_post.strip()

    return state

graph = StateGraph(graph_schema)

graph.add_node('create_post', createPost)
graph.add_node('curate_post', curatePost)

graph.add_edge(START, 'create_post')
graph.add_edge('create_post', 'curate_post')
graph.add_edge('curate_post', END)

pydantic_graph = graph.compile()

print(pydantic_graph.get_graph().draw_mermaid())

result = pydantic_graph.invoke(
     {
      "topic":"How AI can contribute in medical sector",
      "post" : "",
      "curated_post": ""
      })
print(result)