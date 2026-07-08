from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
load_dotenv()
model=ChatAnthropic(
    model="claude-3.0-100k"
)
result= model.invoke("Why u are so beautiful?")
print(result.content)