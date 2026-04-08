from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")

#1st prompt
template1=PromptTemplate(template="Write a detailed report on {topic}",
                         input_variables=["topic"]) #single text with placeholders for input variables

prompt1=template1.invoke({"topic":"Cricekt World Cup 2026"})
print(prompt1)
result=model.invoke(prompt1).content #doing .content is important because the result of model.invoke is an object that contains various information about the response, including the generated text, metadata, and other details. By accessing the .content attribute, we can extract just the generated text from the response object, which is what we are interested in for our output.
print(result)
print("******************************************************")

template2=PromptTemplate(template="Write a 4 point summary on {topic} in less than 100 words",
                         input_variables=['topic']) #single text with placeholders for input variables}",

prompt2=template2.invoke({"text":str(result)}) #we can also pass the result of the first prompt as input to the second prompt. Still type casting to string just to be safe, as the result might be in a different format.
print(prompt2)
result2=model.invoke(prompt2).content
print(result2)

#model.invoke is used when we want full control over the prompt and its formatting, while template.invoke is used when we want to generate a prompt based on a predefined template and input variables.
#We can make the response way shorter

#For this wew will use StrOutputParser

parser=StrOutputParser()

chain=template1 | model | parser | template2 | model | parser
#we can also use the pipe operator to chain the prompt, model and parser together. This will allow us to get the final output in a single step.

result=chain.invoke({"topic":"English Premier League 2023-2024"})
print(result.content)

#Do note that the output of the chain will be in the format of the final output of the last model, which is the summary in this case. The StrOutputParser will ensure that the output is a string, which is what we want for our summary.

#We want the model to write StrcuturedOutput like JSON. For this we can use the StructuredOutputParser. This will allow us to get the output in a structured format, which can be easily parsed and used for further processing.