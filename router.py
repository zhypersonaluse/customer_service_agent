from dotenv import load_dotenv

load_dotenv()


from typing import Literal

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field


class RouteQuery(BaseModel):
    """This class is used to instruct the agent to the specific direction."""

    router: Literal["checkprice", "customerservice", "retrieveorder"] = Field(
        ...,
        description="""Find what the customer wants to do today from below options?
        1. checkprice; 2. customerservice, 3.retrieveorder""",
        # 1. checkprice: check the price of a product
        # 2. customerservice: connect to customer service
        # 3. retrieveorder: retrieve an order details"""
    )


llm = ChatOpenAI(model="gpt-4o")
structured_output = llm.with_structured_output(RouteQuery)

system_message = """
    You are an online shopping assistant for our customers. our customers will have some requests 
    when they chat with you. Your task is to help locate the best tools to help customers resolve
    their requests. below are some functions to start:
        1. checkprice: check the price of a product
        2. customerservice: connect to customer service
        3. retrieveorder: retrieve an order details
"""
route_prompt = ChatPromptTemplate([("system", system_message), ("human", "{question}")])

router_llm = route_prompt | structured_output

# res = router_llm.invoke({"question": "Past Order"})

# print("Test")
