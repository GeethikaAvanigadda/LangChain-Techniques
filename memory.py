from langchain_core.messages import HumanMessage, AIMessage
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.chains import ConversationChain

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model ="qwen/qwen3.8-27b", temperature=0.3)

memory = ConversationBufferMemory()

conversation =ConversationChain(
    llm= model,
    memory = memory,
    verbose= True
)

response1= conversation.predict(input ='My name is Geethika')
print(response1)

response2 = conversation.predict(input ="what is my name?")
print(response2)

print(memory.buffer)





# #Memory Building using list
# chat_history =[]

# user_msg = "My name is Geethika"
# chat_history.append(HumanMessage(content=user_msg))

# response = model.invoke(chat_history)
# chat_history.append(AIMessage(content=response.content))

# user_msg = "what is my name?"
# chat_history.append(HumanMessage(content=user_msg))

# response = model.invoke(chat_history)
# chat_history.append(AIMessage(content=response.content))

# print(response.content)


