from typing import Literal
from typing_extensions import TypedDict
from langgraph.graph import START,END, StateGraph

#define state
class State(TypedDict):
    order: str

#build nodes
def take_order(state: State)-> State:
    return {"order": state.get("order","")+ "-> order is recieved"}

def make_hot_drink(state:State) -> State:
    return {"order": state.get("order", "") + " -> steaming the milk, here is your hot drink!"}

def make_iced_drink(state:State) -> State:
    return {"order": state.get("order", "") + " -> Adding Ice,here is your iced drink!"}

#routing logic
def hot_or_iced(state:State) -> Literal["make_hot_drink","make_iced_drink"]:
    if "iced" in state.get("order","").lower():
        return "make_iced_drink"
    return "make_hot_drink"

#build graph
builder = StateGraph(State)
builder.add_node("take_order",take_order)
builder.add_node("make_hot_drink",make_hot_drink)
builder.add_node("make_iced_drink",make_iced_drink)

builder.add_edge(START,"take_order")
builder.add_conditional_edges("take_order",hot_or_iced)
builder.add_edge("make_hot_drink",END)
builder.add_edge("make_iced_drink",END)

#Compile Graph
graph = builder.compile()

#invoke the Graph
if __name__ == "__main__":
    print(graph.invoke({"order":"one iced latte please"}))
    print(graph.invoke({"order":"one Cappuccino please"}))