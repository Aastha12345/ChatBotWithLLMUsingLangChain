from typing_extensions import Annotated, TypedDict
from langchain_core.runnables import RunnableConfig
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages
from langchain_core.prompts.chat import (
    BaseMessage,
    HumanMessage
)

from .llm_factory import get_llm

class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# checkpointer = InMemorySaver()
graph = StateGraph(State)
llm = get_llm()

def get_last_message(state: State):
    if (len(state["messages"]) > 0):
        return state["messages"][-1]
    return BaseMessage(content = "NO MESSAGE KEYWORD")

def chat_node(state : State): 
    # Take the last message as input
    ans = llm.invoke(state["messages"])
    print("The type of ans is ")
    print(type(ans))
    return {"messages" : [ans]}


# Add nodes
graph.add_node("chat_node", chat_node)

# Add edges
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)


workflow = graph.compile()
# workflow = graph.compile(checkpointer=checkpointer)


ans1 = workflow.invoke(
    {
        "messages" : [
            HumanMessage(content = "Hi, My name is Andy?")
    ]})

"""
config: RunnableConfig = {"configurable": {"thread_id": "1"}}
ans1 = workflow.invoke(
    {
        "messages" : [
            HumanMessage(content = "Hi, My name is Andy?")
    ]}, config)
"""

print(get_last_message(ans1).content)

# Now invoke again but the prev state should be the beginning point

# get the last state and use it as input
# state_snapshot = workflow.get_state(config)
# recent_state = state_snapshot.values

print("\n")
# input = {"messages": recent_state["messages"] + [HumanMessage(content="Do you know my name. I told it to you")]}
input = {"messages": [HumanMessage(content="Do you know my name. I told it to you")]}

ans2 = workflow.invoke(input)
# ans2 = workflow.invoke(input, config)
print(get_last_message(ans2).content)
