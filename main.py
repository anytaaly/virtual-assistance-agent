from dotenv import load_dotenv
load_dotenv()


from langchain_core import __version__ as core_version
from langgraph import __version__ as lg_version
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic


print(f"LangChain Core Version: {core_version}")
print(f"LangGraph Version: {lg_version}")

def main():
    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
    response = llm.invoke("Say 'setup complete' in a single line.")
    print(f"Response from ChatOpenAI: {response}")



if __name__ == "__main__":
    main()