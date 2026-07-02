#Load a doucment using a text loader class to import data
#We will use a recursive character text splitter to split the document into smaller chunks
#We will then use a sentence transformer to create embeddings for each chunk of text
#Why do we do this? Because we want to be able to search for relevant chunks of text when we ask a question, rather than searching through the entire document
#Embedding models work better when we are havgin smaller chunks of text

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA

#step 1 load the credentials
load_dotenv()

#Step 2: Load the document
loader = TextLoader('docs.txt')
documents = loader.load()

#Step 3: Split the document into smaller chunks
text_splitter=RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=200)
docs=text_splitter.split_documents(documents)

#Step 4: Convert text embeddings and store in FAISS
embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-3-small")
vectorstore = FAISS.from_documents(docs, embeddings)

#Step 5: Create a retriever and a question answering chain
retriever = vectorstore.as_retriever()

#Step 6: Initialize a model
model = ChatGoogleGenerativeAI(model="models/gemini-2.5-flash")

#Step 7: Create a Retrieval QA Chain
chain = RetrievalQA.from_chain_type(llm=model, retriever=retriever)

#Step 8: Manually query a model and retrieve relevant docs
query = "What are the key takeaways from the document?"
response = chain.invoke(query)

print(response)
