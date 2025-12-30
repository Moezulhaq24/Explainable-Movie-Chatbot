from rdflib import Graph, Namespace, Literal, URIRef, RDF
from rdflib.namespace import XSD
from data_preprocessing import load_and_clean_data
from config import KG_PATH, RDF_NAMESPACE
import os

def create_knowledge_graph():
    """Convert movie data to RDF knowledge graph"""
    print("Loading and cleaning data...")
    movies_df = load_and_clean_data()
    
    print("Creating RDF graph...")
    ex = Namespace(RDF_NAMESPACE)
    g = Graph()
    g.bind("ex", ex)
    
    total_movies = len(movies_df)
    
    for idx, (_, movie) in enumerate(movies_df.iterrows()):
        if idx % 1000 == 0:
            print(f"Processing movie {idx}/{total_movies}...")
        
        # Create movie URI
        movie_id = str(movie['id']).replace('.', '_')
        movie_uri = ex[f"movie_{movie_id}"]
        
        # Add type
        g.add((movie_uri, RDF.type, ex.Movie))
        
        # Add basic properties
        g.add((movie_uri, ex.title, Literal(str(movie['title']))))
        g.add((movie_uri, ex.rating, Literal(float(movie['rating']), datatype=XSD.float)))
        g.add((movie_uri, ex.release_date, Literal(str(movie['release_date']))))
        g.add((movie_uri, ex.description, Literal(str(movie['overview']))))
        
        # Add runtime
        if movie['runtime'] > 0:
            g.add((movie_uri, ex.runtime, Literal(int(movie['runtime']), datatype=XSD.integer)))
        
        # Add genres
        if isinstance(movie['genres'], list):
            for genre in movie['genres']:
                if genre:
                    g.add((movie_uri, ex.hasGenre, Literal(str(genre))))
        
        # Add cast
        if isinstance(movie['cast_list'], list):
            for actor in movie['cast_list']:
                if actor:
                    g.add((movie_uri, ex.stars, Literal(str(actor))))
        
        # Add directors
        if isinstance(movie['directors'], list):
            for director in movie['directors']:
                if director:
                    g.add((movie_uri, ex.directedBy, Literal(str(director))))
    
    # Save to file
    print(f"\nSaving knowledge graph to {KG_PATH}...")
    os.makedirs(os.path.dirname(KG_PATH), exist_ok=True)
    g.serialize(destination=KG_PATH, format='turtle')
    
    # Print statistics
    print("\n" + "="*60)
    print("KNOWLEDGE GRAPH STATISTICS")
    print("="*60)
    print(f"Total triples: {len(g)}")
    print(f"Total movies: {total_movies}")
    print("="*60)
    
    return g

if __name__ == "__main__":
    create_knowledge_graph()