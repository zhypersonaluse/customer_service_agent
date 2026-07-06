from state import GraphState
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

ORDER = {
    "OD12345": {"apple": 1.99},
    "OD23455": {"banana": 2.00},
}

llm = ChatOpenAI()


def retrieve_order(state: GraphState):
    """
    retrieve the order associate to an order number
    """
    print("----------RetrieveOrder--------------")
    system_prompt = """
        You are assistant in a shopping store, please retrieve the order number from the customer questions.
        only one word is need.
        The question is {question}
    """
    system_prompt = PromptTemplate.from_template(system_prompt)
    chain = system_prompt | llm | StrOutputParser()
    order_number = chain.invoke(input={"question": state["question"]})
    print("order_number--------", order_number)
    order_details = ORDER.get(order_number, None)
    return {"order_number": order_number, "prev_stage":"retrieveorder","order_details":order_details}
    