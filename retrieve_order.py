from state import GraphState

ORDER = {
    "OD12345": ["apple", 1.99],
    "OD23455": ["banana", 2.00],
}


def retrieve_order(GraphState):
    """
    retrieve the order associate to an order number
    """
    order_number = GraphState["order_number"]
    order_details = ORDER.get(order_number, None)
    if order_details is None:
        return {"Order Details"}
