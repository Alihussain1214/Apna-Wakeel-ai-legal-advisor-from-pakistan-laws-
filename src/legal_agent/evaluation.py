from langchain_google_genai import GoogleGenerativeAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
from retriever import vector_retriever
from assistant import questions
from tqdm import tqdm
import numpy as np
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Initialize embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=GOOGLE_API_KEY
)

faithfulness = []
relevance = []

for i, (question, response) in enumerate(tqdm(questions.items()), start=1):
    docs = vector_retriever.get_relevant_documents(question)
    if not docs:
        print(f"\nQuestion {i}: No documents retrieved.")
        continue
    
    context_texts = [doc.page_content for doc in docs]

    # Embed context docs, question, and response
    context_embeddings = embeddings.embed_documents(context_texts)
    question_embedding = embeddings.embed_query(question)
    response_embedding = embeddings.embed_query(response)
    
    context_embeddings = np.array(context_embeddings)
    question_embedding = np.array(question_embedding).reshape(1, -1)
    response_embedding = np.array(response_embedding).reshape(1, -1)

    # Compute cosine similarities
    context_sim = cosine_similarity(context_embeddings, response_embedding)
    response_sim = cosine_similarity(question_embedding, response_embedding)

    faithfulness.append(context_sim.mean())
    relevance.append(response_sim.mean())

    print(f"Question {i}:")
    print(f"Context-Response Similarity (Faithfulness): {context_sim.mean():.4f}")
    print(f"Question-Response Similarity (Relevance): {response_sim[0,0]:.4f}")
    print("--------------------------")

avg_faithfulness = sum(faithfulness) / len(faithfulness) if faithfulness else 0
avg_relevance = sum(relevance) / len(relevance) if relevance else 0

print(f"Average Faithfulness: {avg_faithfulness:.4f}")
print(f"Average Relevance: {avg_relevance:.4f}")
