import os
# Set OPENAI_API_KEY in your environment (see .env.example).

from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
import requests
from langchain_community.tools import DuckDuckGoSearchResults
search_tool=DuckDuckGoSearchResults()

@tool
def weather_tool(city:str) -> str:
    """ This will return the weather of the city """
    url = f'https://api.weatherstack.com/current?access_key={os.environ["WEATHERSTACK_API_KEY"]}&query={city}'


    response = requests.get(url)

    return response.json()

llm= ChatOpenAI()
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub
prompt= hub.pull("hwchase17/react")

agent1= create_react_agent(
    llm=llm,
    tools=[weather_tool,search_tool],
    prompt=prompt
)

execute_agent=AgentExecutor(
    agent=agent1,
    tools=[search_tool,weather_tool],
    verbose=True
)


response = execute_agent.invoke({"input": "Find the capital of Maharashtra, then find it's current weather condition"})
print(response)

response['output']




