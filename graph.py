from dotenv import load_dotenv

load_dotenv()

from langgraph.graph import END, StateGraph
from router import router_llm
from state import GraphState
from router import RouteQuery
from checkprice import check_price
from generate import generate_output
from retrieve_order import retrieve_order


def router_starter(state: GraphState):
    """This is the router to decide the start point of a subworflow"""
    print("---------------------------Router Started")
    question = state["question"]
    subwork_start: RouteQuery = router_llm.invoke({"question": question})
    print("----------------------Router ended")
    return subwork_start.router


workflow = StateGraph(GraphState)

workflow.add_node("checkprice", check_price)
# workflow.add_node("customerservice",customer_service)
workflow.add_node("retrieveorder",retrieve_order)

workflow.set_conditional_entry_point(
    router_starter,
    {
        "checkprice": "checkprice",
        #  "customerservice": "customerservice",
        "retrieveorder": "retrieveorder"
    },
)

workflow.add_node("generate", generate_output)
workflow.add_edge("checkprice", "generate")
workflow.add_edge("retrieveorder", "generate")
workflow.add_edge("generate", END)

app = workflow.compile()

# app.get_graph().draw_mermaid_png(output_file_path="./final_graph.png")
app.invoke(input={"question": "Could you check my order details? The order number is pp12345"})
print("end")
