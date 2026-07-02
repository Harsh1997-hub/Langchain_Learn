

from langchain_google_genai import ChatGooglegenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence,RunnableParallel

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
prompt1=PromptTemplate.from_template("Generate a tweet about {topic}",input_variables=["topic"])

prompt2=PromptTemplate.from_template("Generate 5 short answers from the following {text}",input_variables=["text"])

prompt3 = PromptTemplate.from_template("Merge the provided notes and quiz into a single document \n notes: {notes}, quiz: {quiz}")

parser = StrOutputParser()
runnable_chain=RunnableParallel(
    {
        "notes": RunnableSequence(prompt1, model, parser),
        "quiz": RunnableSequence(prompt2, model, parser)
    }
)

final_chain = prompt3 | model | parser
chains = runnable_chain | final_chain
result = chains.invoke({"topic":"AI in healthcare"})

print(result.text)