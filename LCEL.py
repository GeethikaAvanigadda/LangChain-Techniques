from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langchain_core.runnables import RunnableParallel,RunnablePassthrough

load_dotenv()

model = ChatGroq(model="qwen/qwen3.8-27b", temperature=0)

parser = StrOutputParser()

#Runnable Passthrough
summary_prompt = PromptTemplate.from_template(
    '''Summarize {topic} in 3 simple lines'''
)

sum_chain = summary_prompt|model|parser

chain = RunnableParallel({
    "topic": RunnablePassthrough(), 
    "summary": sum_chain
})

result = chain.invoke("Langchain")

print(result["topic"])
print(result["summary"])


# #Runnable Parallel  
# summary_prompt = PromptTemplate.from_template(
#     '''Summarize {topic} in 3 simple lines'''
# )

# example_prompt = PromptTemplate.from_template(
#     '''Give 3 real world examples of {topic}'''
# )

# quiz_prompt = PromptTemplate.from_template(
#     '''Create 3 Quiz questions about {topic} '''
# )

# sum_chain = summary_prompt|model|parser
# ex_chain = example_prompt|model| parser
# qui_chain = quiz_prompt|model|parser


# # summary = sum_chain.invoke({"topic":"Generative AI"})
# # print(summary)

# # examples = ex_chain.invoke({"topic":"Generative AI"})
# # print(examples)

# parallel_chain = RunnableParallel({
#     "summary":sum_chain,
#     "examples":ex_chain,
#     "quiz":qui_chain
# })
# result = parallel_chain.invoke({"topic":"Generative AI"}) 

# for i in result:
#     print(result[i],end="\n")





# #Runnable Sequence
# prompt = PromptTemplate.from_template(
#     '''create a short blog intro about {topic} in simple telugu'''
# )
# chain = prompt | model | parser

# result = chain.invoke({"topic":"AI"})

# print(result)