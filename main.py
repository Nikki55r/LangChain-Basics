from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from tavily import TavilyClient

tavily = TavilyClient()
@tool
def Search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for query")
    tavilyResp = tavily.search(query=query)
    return tavilyResp

# llm = ChatGoogleGenerativeAI(model="gemini-3-pro-preview")
llm = ChatOllama(temperature=0, model='llama3.1:8b')
tools= [Search] #We need to provide the list of the tools
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-basics!")
    resp = agent.invoke({"messages":HumanMessage(content="What is the weather in Bangalore")})
    print(resp)

if __name__ == "__main__":
    main()
