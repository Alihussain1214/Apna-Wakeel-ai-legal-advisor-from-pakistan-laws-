from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain.chains import RetrievalQA
from dotenv import load_dotenv
import os

load_dotenv()
GOOGLE_API = os.getenv("GOOGLE_API_KEY")

embedder = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    api_key=GOOGLE_API
)

vector_store = Chroma(
        persist_directory="chroma_db",
        embedding_function=embedder
)

vector_retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 2})

# while(True):
#     query = input("You: ")
#     if "exit" in query:
#         print("Exiting...")
#         break

#     docs = retriever.invoke(query)
#     print("Relevant Documents:")
#     for i, doc in enumerate(docs, 1):
#         print(f"\nDocument {i}:")
#         content = doc.page_content
#         sources = doc.metadata
#         print(f"Content: {content}")
#         print(f"Metadata: {sources}")