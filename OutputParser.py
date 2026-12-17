from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv()

prompt=PromptTemplate.from_template('''
Analyse this restaurant review.
Review : {review}
return only json with these keys:
{{
    "sentiment":"Psitive/Negative/Mixed,
    "reason":"Short Reason",
    "rating":"rating out of 5"

}}
''')

model = ChatGroq(model = 'qwen/qwen3.8-27b',temperature=0)

parser =JsonOutputParser()

chain = prompt|model|parser

result = chain.invoke({"review":"Fodd was very tasty but delivery was very late"})

print(result)
print(result['sentiment'])
print(result['reason'])
print(result['rating'])

# #Stroutputparser

# model = ChatGroq(model="qwen/qwen3.8-27b",temperature=0)

# prompt =PromptTemplate.from_template("Explain {topic} in simple words in a sentence")

# parser = StrOutputParser()

# chain = prompt | model | parser

# result = chain.invoke({"topic":"AI"})

# print(result)