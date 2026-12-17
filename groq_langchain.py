from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model= ChatGroq(model= "qwen/qwen3.8-27b",temperature=0)
response= model.invoke("EXPLAIN ABOUT YOU IN SINGLE LINE")
print(response)