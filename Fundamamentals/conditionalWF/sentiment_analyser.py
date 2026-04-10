from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from typing import TypedDict,List, Literal
from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel, Field

load_dotenv()

if "GROQ_API_KEY" in os.environ:
    print("Groq key loaded successfully")
else:
    print("Groq key NOT found")

llm = ChatGroq(
    model="qwen/qwen3-32b",
    temperature=0
)

class sentimentSchema(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(description="Sentiment of the review")
    



class DiagnosisSchema(BaseModel):
    issue_type: Literal[
        "bug",
        "feature_request",
        "billing",
        "account",
        "performance",
        "ux",
        "integration",
        "security",
        "other"
    ]
    
    tone: Literal[
        "angry",
        "frustrated",
        "neutral",
        "confused",
        "happy",
        "urgent_request"
    ]
    
    urgency: Literal[
        "low",
        "medium",
        "high",
        "critical"
    ]

structured_diagnosis_model = llm.with_structured_output(DiagnosisSchema)
structured_model = llm.with_structured_output(sentimentSchema)

""" prompt = 'what is the sentiment of the following review- the software is too good'

res = structured_model.invoke(prompt) """

class ReviewState(TypedDict):
    review: str
    sentiment: Literal["positive", "negative"]
    diagnosis: dict
    response: str

def find_sentiment(state: ReviewState):
    prompt = f"for the following review find out the sentiment \n {state['review']}"

    sentiment = structured_model.invoke(prompt).sentiment

    return { 'sentiment': sentiment}

def positive_response(state: ReviewState):
    prompt = f"""write a warm thank-you message to this review:

   "{state['review']}"

    Also kindly ask the user to leave feedback on our website
    """

    response = llm.invoke(prompt).content
    return {'response': response}

def run_diagnosis(state: ReviewState):
    prompt = f"""Diagnose this negative review:
    {state['review']}
    Return issue_type, tone, urgency.
    """

    response = structured_diagnosis_model.invoke(prompt)

    return {'diagnosis': response.model_dump() }

def negative_response(state: ReviewState):
    diagnosis = state['diagnosis']

    prompt = f"""You are a support assistant.
    
    IMPORTANT:
    - Do NOT include any reasoning, thinking, or <think> tags
    - Only return the final answer

    The user had a '{diagnosis['issue_type']}' issue, sounded '{diagnosis['tone']}', and urgency is '{diagnosis['urgency']}'.

    Write an empathetic, helpful resolution message.
    
    """
    response = llm.invoke(prompt).content
    response = clean_response(response)

    return {'response': response}

def clean_response(text: str) -> str:
    if "<think>" in text:
        text = text.split("</think>")[-1]
    return text.strip()

def check_sentiment(state: ReviewState)->Literal['positive_response', 'run_diagnosis']:
    if state['sentiment'] == "positive":
        return 'positive_response'
    else :
        return 'run_diagnosis'
    
graph = StateGraph(ReviewState)

graph.add_node('find_sentiment' , find_sentiment)
graph.add_node('positive_response', positive_response)
graph.add_node('run_diagnosis', run_diagnosis)
graph.add_node('negative_response', negative_response)



graph.add_edge(START , 'find_sentiment')
graph.add_conditional_edges('find_sentiment', check_sentiment)
graph.add_edge('positive_response', END)

graph.add_edge('run_diagnosis', 'negative_response')
graph.add_edge('negative_response', END)

res = graph.compile()

init_state = {
    'review': "This app is completely broken! I was charged twice and no one is responding. Fix this immediately!"
}
""" final_res = res.invoke(init_state) """

""" print(final_res) """