from typing import TypedDict
from langgraph.graph import StateGraph,START,END

#define state
class State(TypedDict):
    input:str

#Nodes
def barista(state:State) -> State:
    return {"input":state.get("input","") + "-> Here is your coffee, Enjoy it!"}

#Build Graph
builder = StateGraph(State)
builder.add_node("barista",barista)
builder.add_edge(START,"barista")
builder.add_edge("barista",END)

#compile Graph
graph = builder.compile()

#invoke the graph
if __name__ == "__main__":
    result = graph.invoke({"input": "one latte please"})
    print(result)
