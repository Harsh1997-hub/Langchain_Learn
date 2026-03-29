from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv() # loading environment variables from .env file

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash") #selecting the model to use
prompt = "What is the capital of India"
result = model.invoke(prompt) #invoking the model with the prompt and storing the result in a variable
print(result.content) # I dont want the metadata to be displayed, just the content of the response

 
#Note that this program does not have any memory. It will not remember previous interactions. Each time you run the program, it will start fresh without any knowledge of past conversations.

