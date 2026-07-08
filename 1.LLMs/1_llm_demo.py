# from langchain import OpenAI
# from dotenv import load_dotenv
# load_dotenv()
# llm = OpenAI(model='openai/gpt-oss-120b')
# result=llm.invoke("What is the capital of Bangladesh")
# print(result)

from dotenv import load_dotenv
from langchain_groq import Groq

load_dotenv()

llm = Groq(
    model="openai/gpt-oss-20b",
    temperature=0,
)

response = llm.invoke("What is the capital of Bangladesh?")

print(response.content)
