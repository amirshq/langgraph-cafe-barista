from langgraph.graph import StateGraph, START, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# setup model
load_dotenv()
model_llm = ChatOpenAI(model="gpt-4o-mini")

MENU = {"espresso": 2.50, "americano": 3.00, "latte": 3.50, "cappuccino": 3.75, "mocha": 4.00}
SIZE_EXTRA = {"small": 0.00, "medium": 0.50, "large": 1.00}


# define tools
@tool
def get_menu() -> str:
    """Return the list of drinks the cafe sells with their small-size price"""
    return ", ".join(f"{drink} ${price:.2f}" for drink, price in MENU.items())

@tool
def get_price(drink: str, size: str) -> float:
    """Return the price in dollars of a drink (e.g. latte) in a size (small, medium or large)"""
    return MENU[drink.lower()] + SIZE_EXTRA[size.lower()]

@tool
def calculate_total(prices: list[float]) -> float:
    """Return the sum of a list of prices"""
    return round(sum(prices), 2)

@tool
def apply_discount(total: float, percent: float) -> float:
    """Return the total after taking off a discount percentage (e.g. 10 for 10%)"""
    return round(total * (1 - percent / 100), 2)

tools = [get_menu,get_price, calculate_total, apply_discount]
model_llm_with_tools = model_llm.bind_tools(tools)


system_message = SystemMessage(
    content="You are a friendly barista. Use your tools for the menu and for every price "
            "calculation. Students get a 10% discount."
)

# build nodes
def barista_agent(state: MessagesState) -> MessagesState:
    reply = model_llm_with_tools.invoke([system_message] + state["messages"])
    return {"messages": [reply]}

# build graph
builder = StateGraph(MessagesState)
builder.add_node("barista_agent", barista_agent)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "barista_agent")
builder.add_conditional_edges("barista_agent", tools_condition)
builder.add_edge("tools", "barista_agent")


# compile graph
graph = builder.compile()


# invoke graph
if __name__ == "__main__":
    result = graph.invoke({
        "messages": [HumanMessage(content="I'm a student. One large latte and two small espressos, what do I pay?")]
    })
    for message in result["messages"]:
        message.pretty_print()
