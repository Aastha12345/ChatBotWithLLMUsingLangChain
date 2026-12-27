from typing_extensions import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_core.prompts.chat import (
    BaseMessage,
    HumanMessage
)

from .llm_factory import get_llm

class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

graph = StateGraph(State)
llm = get_llm()

def get_last_message(state: State):
    if (len(state["messages"]) > 0):
        return state["messages"][-1]
    return BaseMessage(content = "NO MESSAGE KEYWORD")

def chat_node(state : State): 
    # Take the last message as input
    messages = state["messages"]
    input = messages[-1]

    ans = llm.invoke(input.content)
    print("The type of ans is ")
    print(type(ans))
    return {"messages" : [ans]}


# Add nodes
graph.add_node("chat_node", chat_node)

# Add edges
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)


workflow = graph.compile()

ans = workflow.invoke({
    "messages" : [
        HumanMessage(content = "Hi, What is your name?")
    ]})


print(get_last_message(ans).content)