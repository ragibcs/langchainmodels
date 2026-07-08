from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

model=ChatGoogleGenerativeAI(
    model="gemini-3.5"
)
result= model.invoke("why u r so beautiful?")
print(result.content)