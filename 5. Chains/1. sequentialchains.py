from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_cro.output_parsers import StrOutputParser

load_dotenv()

model = CHATGoogleGenerativeAI(model="gemini-2.5-flash")

prompt1=PromptTemplate(template="Generate a detailed report on {topic}.",input_variables=["topic"])

parser=StrOutputParser()

prompt2=PromptTemplate(template="Summarize the following report in 3 sentences: {report}",input_variables=["report"])


chain = prompt1 | model | parser | prompt2 | model | parser
report = chain.invoke({"topic": "the impact of climate change on agriculture"})

