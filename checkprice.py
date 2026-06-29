from typing import Dict, Any

from state import GraphState
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

PRICE_CATALOG = {"apple": 1.99, "banana": 0.5, "meat": 5.99}

llm = ChatOpenAI()


def get_prod_id(state: GraphState):
    system_prompt = """
        You are assistant in a shopping store, please retrieve the product name from the customer questions.
        only one word is need.
        The question is {question}
    """
    system_prompt = PromptTemplate.from_template(system_prompt)
    chain = system_prompt | llm | StrOutputParser()
    prod_id = chain.invoke(input={"question": state["question"]})
    print("prod_id--------", prod_id)
    return prod_id


def check_price(state: GraphState) -> Dict[str, float]:
    """
    This function is used to check the price of a product
    """
    get_prod_id(state)
    prod_id = get_prod_id(state)
    price = PRICE_CATALOG.get(prod_id.lower(), None)
    print("price--------------", price)
    return {"item_price": price, "prev_stage": "checkprice", "prod_id": prod_id}
