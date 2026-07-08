from langchain_huggingface import  HuggingFacePipeline, ChatHuggingFace
from dotenv import load_dotenv
load_dotenv()
import os
os.environ['HF_HOME']= "/mnt/win_ii/LangChain Models/2.ChatModels/hf_cache"

llm=HuggingFacePipeline.from_model_id(
    model_id="openai/gpt-oss-20b",
    task="text-generation",
    max_new_tokens=100

)

model= ChatHuggingFace(
    llm=llm
)
result= model.invoke("Why arch linux is better than ubuntu")
print(result.content)
