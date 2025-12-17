import os
from dotenv import load_dotenv

from langchain.agents import initialize_agent, AgentType
from langchain.chat_models import ChatOpenAI
from langchain.tools import tool

from tools.weather import get_weather

# Load environment variables
load_dotenv()

# Initialize LLM via OpenRouter
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# Convert weather function into LangChain tool
@tool
def weather_tool(city: str) -> str:
    """Get the current weather of a city"""
    return get_weather(city)

# Initialize agent
agent = initialize_agent(
    tools=[weather_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)
