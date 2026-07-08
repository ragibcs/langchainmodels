from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
model=ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=1.5,
    model_kwargs={
        "max_completion_tokens": 100
    }
)
request = model.invoke("write a five line poem on cricket?")
print(request.content)
