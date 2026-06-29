from dotenv import load_dotenv

load_dotenv()

from state import GraphState
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain.messages import SystemMessage
from langchain_core.prompts import PromptTemplate

llm = ChatOpenAI(model="gpt-4o")


def generate_output(state: GraphState):
    """
    generate results based on prev result
    """
    print("------GENERATE------------")
    prev_stage = state["prev_stage"]
    if prev_stage == "checkprice":
        print("GENERATE CHECK PRICE")
        system_prompt = """
            You are a shopping assistant, the customer will ask you about the price of an item.
            the question is {question}
            Please respond him with below info:
            product: {prod_id}
            price: {item_price} 
        """
        system_prompt = PromptTemplate.from_template(system_prompt)
        chain = system_prompt | llm | StrOutputParser()
        output = chain.invoke(
            {
                "question": state["question"],
                "prod_id": state["prod_id"],
                "item_price": state["item_price"],
            }
        )
        print("---------------Output--------------")
        print(output)
        return {"output": output}
