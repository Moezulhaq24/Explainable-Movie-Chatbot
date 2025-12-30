import os
from dotenv import load_dotenv

load_dotenv()

# Paths
KG_PATH = r"D:\BSAI 5th Semester\KRR Lab\New folder\kg\kg_data.ttl"
FAISS_PATH = r"D:\BSAI 5th Semester\KRR Lab\New folder\embeddings"
MOVIES_CSV = r"D:\BSAI 5th Semester\KRR Lab\New folder\archive (1)\movies_metadata.csv"
CREDITS_CSV = r"D:\BSAI 5th Semester\KRR Lab\New folder\archive (1)\credits.csv"

# Models
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "llama-3.3-70b-versatile"
RDF_NAMESPACE = "http://example.org/krr/"

# APIs
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
HF_TOKEN = os.getenv("HuggingFace_API_KEY")

# RAG Settings
TOP_K_RESULTS = 4
MAX_SPARQL_RESULTS = 10