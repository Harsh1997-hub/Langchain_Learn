from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain


load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
prompt = PromptTemplate.from_template("Suggest a catchy blog title about {topic}?",
                                       input_variables=["topic"])

chain = RunnableSequence(
    chains=[prompt, model])
topic = "3I Atlas Interstellar object"
response = chain.invoke({"topic": topic})
print(response.content) 