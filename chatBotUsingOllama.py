from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
load_dotenv()


def main():
    print("Hello from langchain-basics!")
    print(os.environ.get("OPENAI_API_KEY"))
    information = """
        (born 17 September 1950) is an Indian politician who has served as the prime minister of India since 2014. Modi was the chief minister of Gujarat from 2001 to 2014 and is the member of parliament (MP) for Varanasi. He is a member of the Bharatiya Janata Party (BJP) and of the Rashtriya Swayamsevak Sangh (RSS), a right-wing Hindutva paramilitary volunteer organisation. 
        He is the longest-serving prime minister outside the Indian National Congress.
    """
    summary_template = """"
        Give the information {information} about a person, I want to create:
        1. A short summary
        2. Where he was born
    """
    summary = PromptTemplate(
        input_variables=["information"], template=summary_template
    )
    # llm = ChatOpenAI(temperature=0, model='gpt-4')
    llm = ChatOllama(temperature=0, model='gemma3:270m')
    chain = summary | llm
    resp= chain.invoke(input={'info': information})
    print(resp.content)
main()
