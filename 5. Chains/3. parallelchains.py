from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel

load_dotenv()

model=ChatGoogleGenerativeAI(model="gemini-2.0-pro", temperature=0)
prompt1 = PromptTemplate.from_template("Generate short and simple notes for the following: {topic}?",
                                       input_variables=["topic"])

prompt2 = PromptTemplate.from_template("Generate 5 short question answer from the following: {topic}?",
                                       input_variables=["topic"])

prompt3 = PromptTemplate.from_template("Merge the provided notes and quiz into a single docuemtn \n notes: {notes} \n quiz: {quiz}",
                                       input_variables=["notes", "quiz"])

parser=StrOutputParser()

runnable_chain=RunnableParallel(
    chains={
        "notes": prompt1 | model | parser,
        "quiz": prompt2 | model | parser
    },
)

final_chain = runnable_chain | prompt3 | model | parser

chains = runnable_chain | final_chain

result = chains.invoke({"topic": "Python programming language"})

print(result.content)