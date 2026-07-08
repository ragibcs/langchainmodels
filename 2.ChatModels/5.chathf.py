from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-20b",
    task="text-generation",
    max_new_tokens=2048,           
    temperature=0.7,
)
model = ChatHuggingFace(llm=llm)
result = model.invoke("Why is Linux better than Windows?")
print(result)