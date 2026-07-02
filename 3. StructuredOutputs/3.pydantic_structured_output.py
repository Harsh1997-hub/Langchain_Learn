from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Literal,Optional
from pydantic import BaseModel,Field

load_dotenv() # loading environment variables from .env file

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash") #selecting the model to use

class Review(BaseModel):
    key_themes: Optional[list[str]] = Field(None, description="List of key themes mentioned in the review")
    summary: str = Field(..., description="Brief summary of the review")
    sentiment: Literal["positive", "negative", "neutral"] = Field(..., description="Overall sentiment of the review (positive, negative, neutral)")
    pros: Optional[list[str]] = Field(None, description="List of pros mentioned in the review")
    cons: Optional[list[str]] = Field(None, description="List of cons mentioned in the review")
    name: Optional[str] = Field(None, description="Name of the reviewer")

structured_model=model.with_structured_output(Review,strict=True) #strict mode ensures that the model's response adheres strictly to the defined schema, it will raise an error if the response does not match the schema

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

Reviewed by Harsh on 24 May 2026.
"""
result=structured_model.invoke(prompt)
print(result) 