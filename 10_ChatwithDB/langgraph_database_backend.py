from langgraph.graph import StateGraph, START, END 
from typing import TypedDict, Annotated 
from langchain_core.messages import BaseMessage 
from langchain_openai import ChatOpenAI 
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages 
from dotenv import load_dotenv 
import sqlite3 

load_dotenv()

# Defining LLM 
llm = ChatOpenAI()

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    messages = state['messages']
    response = llm.invoke(messages)
    return {'messages': [response]}

conn = sqlite3.connect(database='chatbot.db', check_same_thread= False)

# Checkpointer 
checkpointer = SqliteSaver(conn = conn)

# Initialising Graph 
graph = StateGraph(ChatState)

# Adding Nodes to the Graph 
graph.add_node('chat_node', chat_node)

# Making connections to the nodes 
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)

# Compiling the Graph 
chatbot = graph.compile(checkpointer=checkpointer)

def retrieve_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):
        all_threads.add(checkpoint['configurable']['thread_id'])
    return list(all_threads)