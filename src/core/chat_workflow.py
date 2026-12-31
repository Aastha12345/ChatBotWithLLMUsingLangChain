import sqlite3
from typing_extensions import Annotated, TypedDict
from langchain_core.runnables import RunnableConfig
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages
from langchain_core.prompts.chat import (
    BaseMessage,
    HumanMessage
)

from langgraph.checkpoint.sqlite import SqliteSaver
from .llm_factory import get_llm

class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

conn = sqlite3.connect("checkpoints.sqlite", check_same_thread=False)
memory = SqliteSaver(conn)

graph = StateGraph(State)
llm = get_llm()

def get_last_message(state: State):
    if (len(state["messages"]) > 0):
        return state["messages"][-1]
    return BaseMessage(content = "NO MESSAGE KEYWORD")

def chat_node(state : State): 
    ans = llm.invoke(state["messages"])
    return {"messages" : [ans]}


# Add nodes
graph.add_node("chat_node", chat_node)

# Add edges
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)


# workflow = graph.compile()
workflow = graph.compile(checkpointer=memory)


"""
ans1 = workflow.invoke(
    {
        "messages" : [
            HumanMessage(content = "Hi, My name is Andy?")
    ]})
"""



# New chat, will add and auto increment id to this config
# Current chat will retreive using that id


config: RunnableConfig = {"configurable": {"thread_id": "1"}}

