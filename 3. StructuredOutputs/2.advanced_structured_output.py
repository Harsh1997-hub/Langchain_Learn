from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional

load_dotenv() # loading environment variables from .env file
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash") #selecting the model to use

#schema in which we want to model to respond, we can also use pydantic models here instead of TypedDict (later)
#Annotated is used to add descriptions to the fields in the TypedDict, which can help the model understand what kind of information is expected in each field.
class Review(TypedDict):
    key_themes: Annotated[Optional[list[str]], "List of key themes mentioned in the review"]
    summary:Annotated[str, "Brief summary of the review"]
    sentiment:Annotated[str, "Overall sentiment of the review (positive, negative, neutral)"]
    pros:Annotated[Optional[list[str]], "List of pros mentioned in the review"]
    cons:Annotated[Optional[list[str]], "List of cons mentioned in the review"]


structured_model =model.with_structured_output(Review)

prompt ="""The Google Pixel series has received positive reviews for its outstanding camera quality, powerful performance, and AI-driven features.
The Pixel 9 series includes models like the Pixel 9 Pro and Pixel 9 Pro XL, which offer advanced camera capabilities and a smooth user experience. 
2
The Pixel 10 series features refined designs and improved durability, with a focus on software updates and AI enhancements. 
2
The Pixel 9a is noted for its value and performance, making it a great option for budget-conscious consumers. 
1
Overall, Google Pixel phones are praised for their camera quality, dependable performance, and generative AI features. 
2

For more detailed reviews, you can check the full articles on the respective websites.
"""

result=structured_model.invoke(prompt)

print(result)