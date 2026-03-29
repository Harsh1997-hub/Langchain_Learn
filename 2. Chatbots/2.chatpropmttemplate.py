from langchain.core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv() # loading environment variables from .env file
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash") #selecting the model to use
chat_template=ChatPromptTemplate([
       ('system', "You are a helpful {domain} expert"),
       ('human', "Explain in simple terms, the concept of {question}")
    ]
) # This is a template for the chat conversation. It defines the structure of the messages that will be exchanged between the user and the bot. The SystemMessage sets the context for the conversation, and the HumanMessage represents the user's input.

prompt=chat_template.invoke({
    'domain':"maths",
    'question':"Linear Algebra"
})

print(prompt) # This will print the generated prompt based on the template and the provided input. It will show how the messages are structured according to the template.
result=model.invoke(prompt) # This will invoke the model with the generated prompt and store the result in a variable.
print(result.content) # This will print the content of the response from the model, without any