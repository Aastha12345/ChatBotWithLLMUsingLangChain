
import streamlit as st

from src.core.chat_workflow import workflow, get_last_message
from src.core.data.config_store import get_configs, add_new_config
from langchain_core.messages import HumanMessage


# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="AI Chat",
    page_icon="💬"
)


# -------------------------------
# Sidebar: Conversations
# -------------------------------

st.sidebar.title("Conversations")

conversation_ids = get_configs()

# Initialize selected conversation
if "thread_id" not in st.session_state:
    st.session_state.thread_id = conversation_ids[0]


# New Chat
if st.sidebar.button("+ New Chat", use_container_width=True):

    new_config = add_new_config()

    # Update available conversations
    conversation_ids = get_configs()

    # Select newly created conversation
    st.session_state.thread_id = new_config["configurable"]["thread_id"]

    st.rerun()


# Conversation selector
st.sidebar.radio(
    "Your conversations",
    options=conversation_ids,
    key="thread_id",
    format_func=lambda x: f"Conversation {x}",
    label_visibility="visible"
)


# -------------------------------
# Main Panel: Chat
# -------------------------------

st.title("💬 AI Chat")

config = {
    "configurable": {
        "thread_id": st.session_state.thread_id
    }
}


# Retrieve conversation history
state = workflow.get_state(config)
messages = state.values.get("messages", [])


# Display existing messages
for message in messages:

    role = "user" if isinstance(message, HumanMessage) else "assistant"

    with st.chat_message(role):
        st.markdown(message.content)


# -------------------------------
# User Input
# -------------------------------

if user_input := st.chat_input("Type your message..."):

    # Display human message immediately
    with st.chat_message("user"):
        st.markdown(user_input)

    # Invoke LangGraph
    with st.chat_message("assistant"):

        response_placeholder = st.empty()
        full_response = ""

        # Streaming tokens from LLM and displaying them when they arrive
        for chunk in workflow.stream(
            input = {
                    "messages": [
                        HumanMessage(content=user_input)
                    ]
                },
            config = config,
            stream_mode = "messages",
            version = "v2",
        ):
            if chunk["type"] == "messages":
                message_chunk, metadata = chunk["data"]
                if (metadata.get("langgraph_node") == "chat_node"):
                    if message_chunk.content:
                        full_response += message_chunk.content

                        response_placeholder.markdown(
                            full_response + "▌"
                        )
        
        response_placeholder.markdown(full_response)

    # Refresh conversation history
    st.rerun()
