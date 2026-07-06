from typing import List, TypedDict


class GraphState(TypedDict):
    """
    Represents the state of our graph.

    Attributes:
        question: question
        generation: LLM generation
        web_search: whether to add search
        documents: list of documents
    """

    question: str
    prod_id: str
    item_price: float
    order_number: str
    order_details: dict
    prev_stage: str
    output: str
