import os
from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    model="gpt-4o",
    temperature=0,
    api_key=os.environ["OPENAI_API_KEY"]
)

result = model.invoke("What is the capital of India?")
print(result)
print(result.content)
