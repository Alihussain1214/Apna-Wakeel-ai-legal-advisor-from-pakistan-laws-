import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from splitting import constitution_sections, ppc_sections, crpc_sections, cpc_sections, qso_sections, mflo_sections, sra_sections
from tqdm import tqdm

# Load environment variables
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("Google API key not found in .env file.")

# Set up embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=GOOGLE_API_KEY
)

# Initialize vector store with absolute path
persist_directory = os.path.abspath("./chroma_db")
vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory=persist_directory
)

# Define legal documents
legal_docs = {
    "Pakistan's Constitution": constitution_sections,
    "Pakistan Penal Code": ppc_sections,
    "Code of criminal procedure 1898": crpc_sections,
    "THE CODE OF CIVIL PROCEDURE, 1908": cpc_sections,
    "QANUN-E-SHAHADAT ORDER, 1984": qso_sections,
    "Muslim-Family-Laws-Ordinance-1961": mflo_sections,
    "THE SPECIFIC RELIEF ACT, 1877": sra_sections
}

# Process documents
for source, sections in tqdm(legal_docs.items(), desc="Processing documents"):
    try:
        # Add texts directly without checking for duplicates
        vector_store.add_texts(
            texts=sections,
            metadatas=[{"source": source, "section": i+1} for i in range(len(sections))]
        )
    except Exception as e:
        print(f"Error processing {source}: {e}")

# No need to explicitly persist as Chroma automatically persists when persist_directory is provided
total_sections = sum(len(sections) for sections in legal_docs.values())
print(f"✅ Embeddings generated and stored for {len(legal_docs)} documents with {total_sections} sections!")