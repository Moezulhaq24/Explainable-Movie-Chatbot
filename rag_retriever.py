from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from config import FAISS_PATH, EMBEDDING_MODEL, TOP_K_RESULTS

def load_vector_store():
    """Load FAISS vector store"""
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': True}
    )
    
    vectorstore = FAISS.load_local(
        FAISS_PATH, 
        embeddings,
        allow_dangerous_deserialization=True
    )
    
    return vectorstore

def retrieve_context(question: str, k: int = TOP_K_RESULTS) -> str:
    """Retrieve relevant context from vector store"""
    try:
        print(f"Retrieving top {k} relevant documents...")
        vectorstore = load_vector_store()
        
        docs = vectorstore.similarity_search(question, k=k)
        
        context = "\n\n---\n\n".join([doc.page_content for doc in docs])
        
        print(f"Retrieved {len(docs)} documents")
        return context
        
    except Exception as e:
        print(f"Error retrieving context: {e}")
        return ""

if __name__ == "__main__":
    # Test
    test_question = "Show me thriller movies with high ratings"
    context = retrieve_context(test_question)
    print("\nRetrieved Context:")
    print(context[:500] + "...")