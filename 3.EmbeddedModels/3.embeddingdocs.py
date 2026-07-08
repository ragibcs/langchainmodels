from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

documents = [
    "Linux is open-source and highly customizable.",
    "Windows has broader commercial software support."
]

vectors = embeddings.embed_documents(documents)
query_vector = embeddings.embed_query("Why is Linux better?")

print(str(vectors), str(query_vector))