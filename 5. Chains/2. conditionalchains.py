from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.core.output_parsers import PydanticOutputParser, StrOutputParser
from langchain.schema.runnable import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
parser = StrOutputParser()
class Feedback(BaseModel):
    sentiment:Literal["positive","negative"] = Field(description="The sentiment of the feedback")

parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(template="Classify the sentiment of following feedback text into positive or negative: {feedback}. and provide the output in following format: {response_format}",
                         input_variables=["feedback"],
                         partial_variables={"response_format": parser2.get_format_instructions()})

classifier_chain = prompt1 | model | parser2

prompt2=PromptTemplate(template="Write an appropriate response to this positive feedback: {feedback}",
                       input_variables=["feedback"])
prompt3=PromptTemplate(template="Write an appropriate response to this negative feedback: {feedback}",
                       input_variables=["feedback"])


#one way of writing the chain
branch_chain = RunnableBranch(condition=classifier_chain,branches={"positive": prompt2 | model | parser, "negative": prompt3 | model | parser})

#another way of writing the chain using RunnableLambda
branch_chain2=RunnableLambda(
   (lambda x: x.sentiment=="positive", prompt2 | model | parser,),
   (lambda x: x.sentiment=="negative", prompt3 | model | parser),
   RunnableLambda.default(lambda x: "Invalid sentiment")
)

chain = classifier_chain | branch_chain2

result = chain.invoke({"feedback": "I love the new design of your website!"})
print(result.response)

result = chain.invoke({"feedback": "The customer service was terrible and I am very disappointed."})
print(result.response)

