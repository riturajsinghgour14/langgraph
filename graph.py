from langgraph.graph import StateGraph,START,END
from typing import TypedDict

class State(TypedDict):      # data struture bnaya jo all nodes ppr shareble hogi
    name:str
    greeting:str


def greeting_node1(state:State) :       # node ka function , state hint hai
    name=state["name"]
    greeting=f"hello {name}, how are you"
    return {"greeting":greeting}

def greeting_node2(state:State) :       # node ka function , state hint hai
    name="rahul"
    greeting=f"hello {name}, how are you"
    return {"greeting":greeting}

builder=StateGraph(State)     # create obj

builder.add_node("greeting1",greeting_node1)     # create node , for persastance pass greeting
builder.add_node("greeting2",greeting_node2)     # create node , for persastance pass greeting

builder.add_edge(START,"greeting1")   # create start edge
builder.add_edge("greeting1","greeting2")   # create start edge
builder.add_edge("greeting2",END)      # create end edge

graph=builder.compile()

result=graph.invoke({"name":"mohan"})

print(result)

print(graph.get_graph().draw_ascii())
print(graph.get_graph().draw_mermaid_png(output_file_path="graph.png"))