from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.outputparsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence

load_dotenv()

prompt = PromptTemplate.from_template("Write a joke about {topic}?",input_variables=["topic"])
prompt2 = PromptTemplate.from_template("Explain the following joke: {joke} \n",input_variables=["joke"])

model =ChatGoogleGenerativeAI(model="gemini-2.5-flash")
parser = StrOutputParser()

chain = RunnableSequence(prompt,model,parser,prompt2,model,parser)
# chain = prompt | model | parser | prompt2 | model | parser
result = chain.invoke({"topic":"dogs"})
print(result)
