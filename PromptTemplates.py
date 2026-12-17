# # Single turn prompt
# from langchain_core.prompts import PromptTemplate
# promt =PromptTemplate.from_template(
#     '''
# Explain {topic} in telugu.
# '''
# )

# formatted_prompt = promt.format(topic="Generative AI")
# print(formatted_prompt)



# #Multi turn variables
# from langchain_core.prompts import PromptTemplate

# prompt = PromptTemplate.from_template(
#     '''
# Create a {days}-day travel plan for {destination}.
# Budget: {budget}
# Language: {language}
# '''
# )
# var = prompt.format(
#     days = 3,
#     budget ="100000",
#     language = "English",
#     destination="Paris"

# )
# print(var)

# #chat prompt Template
# from langchain_core.prompts import ChatPromptTemplate

# prompt = ChatPromptTemplate.from_messages(
#     [
#         ("system","you are a friendly teacher"),
#         ("human","Explain {topic}")
#     ]
# )

# message = prompt.format_messages(
#     topic= "Prompt Engineering"
# )
# print(message)

# #Multi Turn Chat
# from langchain_core.messages import HumanMessage

# messages = [
#     HumanMessage(content="who is virat kohli"),
#     HumanMessage(content="where was he born")
# ]
# print(messages)

#chatprompt template & history
from langchain_core.prompts import (ChatPromptTemplate, MessagesPlaceholder)
from langchain_core.messages import HumanMessage

prompt= ChatPromptTemplate.from_messages(
    [
        ("system","you are a helpful teacher"),
        MessagesPlaceholder(variable_name="history"),
        ("human","{question}")
    ]
)
history =[HumanMessage(
    content = "who is virat kohli"
)]
message= prompt.format_messages(
    history=history,
    question ="where was he born?"
)
print(message)