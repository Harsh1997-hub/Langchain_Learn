from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv() # loading environment variables from .env file
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash") #selecting the model to use

#schema in which we want to model to respond, we can also use pydantic models here instead of TypedDict (later)
class Review(TypedDict):
    summary:str
    sentiment:str

structured_output = model.generate(
    "What do you think about the movie 'Inception'?",
    response_schema=Review
) #This is a way to get a structured output from the model without using the with_structured_output method, we can directly pass the response schema to the generate method

structured_model =model.with_structured_output(Review)

prompt ="""
This hardware is great, but the software feels kind of bloated. So many boilerplate code and it is not very user friendly. I would give it a 3 out of 5."""

result=structured_model.invoke(prompt)

print(result)

new_prompt=f"Generate sentiment and summary of the review given. The review is '{prompt}'"
result=model.invoke(new_prompt)
print(result)
