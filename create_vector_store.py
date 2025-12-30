from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from data_preprocessing import load_and_clean_data
from config import FAISS_PATH, EMBEDDING_MODEL
import os

def create_vector_store():
    """Create FAISS vector store from movie data"""
    print("Loading and cleaning data...")
    movies_df = load_and_clean_data()
    
    print("Creating documents...")
    documents = []
    
    for idx, (_, movie) in enumerate(movies_df.iterrows()):
        if idx % 1000 == 0:
            print(f"Processing document {idx}/{len(movies_df)}...")
        
        # Create document text
        genres_str = ', '.join(movie['genres']) if isinstance(movie['genres'], list) else 'Unknown'
        cast_str = ', '.join(movie['cast_list'][:3]) if isinstance(movie['cast_list'], list) else 'Unknown'
        director_str = ', '.join(movie['directors']) if isinstance(movie['directors'], list) else 'Unknown'
        
        doc_text = f"""
Title: {movie['title']}
Rating: {movie['rating']}/10
Release Date: {movie['release_date']}
Genres: {genres_str}
Director: {director_str}
Cast: {cast_str}
Overview: {movie['overview']}
Runtime: {movie['runtime']} minutes
        """.strip()
        
        doc = Document(
            page_content=doc_text,
            metadata={
                'title': movie['title'],
                'rating': movie['rating'],
                'id': movie['id']
            }
        )
        documents.append(doc)
    
    print(f"\nCreating embeddings using {EMBEDDING_MODEL}...")
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': True}
    )
    
    print("Building FAISS index...")
    vectorstore = FAISS.from_documents(
        documents=documents,
        embedding=embeddings
    )
    
    print(f"Saving vector store to {FAISS_PATH}...")
    os.makedirs(FAISS_PATH, exist_ok=True)
    vectorstore.save_local(FAISS_PATH)
    
    print("\n" + "="*60)
    print("VECTOR STORE STATISTICS")
    print("="*60)
    print(f"Total documents: {len(documents)}")
    print(f"Embedding dimension: 384")
    print(f"Index saved to: {FAISS_PATH}")
    print("="*60)
    
    return vectorstore

if __name__ == "__main__":
    create_vector_store()