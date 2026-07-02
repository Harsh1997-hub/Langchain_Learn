from langchain_huggingface import HuggingFaceEmbeddings
# Create an instance of the HuggingFaceEmbeddings class
# you will need an API key from HuggingFace and set it as an environment variable named HUGGINGFACEHUB_API_TOKEN
from dotenv import load_dotenv
import os
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
# Example usage: Get the embedding for a sample text

text = "Delhi is the capital of India."
documents = ["Delhi is the capital of India.",
             "Kolkata is the capital of West Bengal.",
             "Mumbai is the capital of Maharashtra.",
             "Berlin is the capital of Germany.",
             "I love to eat pasta."]

result=embeddings.embed_query(text)

result_doc=embeddings.embed_documents(documents)
print(str(result_doc))

similarity = cosine_similarity([result], result_doc)
#calculating similarity between the query and the document





