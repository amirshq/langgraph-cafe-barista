from langgraph.graph import StateGraph, START, END, MessagesState
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
model_llm = ChatOpenAI(model="gpt-4o-mini")


MENU = {"espresso":2.5 , "americano":3.00, "latte":3.5, "cappucino":3.75, "mocha":4.00}
SIZE_EXTRA = {"small":0.00, "medium":0.50 , "large":1.00}

#Define the tools
@tool
def get_price(drink:str, size:str) -> float:
    """Return the price in dollars of a drink (e.g. latte) in a size (small, medium or large)"""
    return MENU[drink.lower()] + SIZE_EXTRA[size.lower()]

model_llm_with_tool = model_llm.bind_tools([get_price])

#build nodes
def barista_with_tool(state: MessagesState) -> MessagesState:
    return {"messages": [model_llm_with_tool.invoke(state["messages"] or [HumanMessage(content="Hi!")])]}

#build graph
builder = StateGraph(MessagesState)
builder.add_node("barista_with_tool", barista_with_tool)
builder.add_edge(START, "barista_with_tool")
builder.add_edge("barista_with_tool", END)

# compile graph
graph = builder.compile()



# invoke graph
if __name__ == "__main__":
    result = graph.invoke({"messages": [HumanMessage(content="How much is a large latte?")]})
    last_message = result["messages"][-1]
    print("content:", repr(last_message.content))
    print("tool_calls:", last_message.tool_calls)

    result = graph.invoke({"messages": [HumanMessage(content="Hi! Are you open today?")]})
    print("content:", result["messages"][-1].content)
