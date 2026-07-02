from langchain.core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI

#chat template
chat_template=ChatPromptTemplate([
    ('system', "You are a helpful customer support assistant"),
    MessagePlaceholder(variable_name="chat_history"),
    ('human','{query}')
]) #so message placeholder is used to load the chat history and it will be replaced with the actual chat history when the prompt is generated. This allows us to maintain the context of the conversation and provide relevant responses based on the previous interactions. 

#load chat history
chat_history=[]
with open("chatbot_history.txt") as f:
    chat_history.extend(f.readlines())

prompt=chat_template.invoke({
    "chat_history":chat_history,
    "query":"What is the refund status of my order #12345?"
})

print(prompt) # This will print the generated prompt based on the template and the provided input. It will show how the messages are structured according to the template, including the chat history.
