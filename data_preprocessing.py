import pandas as pd
import json
import ast
from config import MOVIES_CSV, CREDITS_CSV

def safe_parse_json(x):
    """Safely parse JSON strings"""
    try:
        if pd.isna(x):
            return []
        if isinstance(x, str):
            return json.loads(x.replace("'", '"'))
        return x
    except:
        return []

def parse_genres(x):
    """Extract genre names from JSON"""
    try:
        genres = safe_parse_json(x)
        if isinstance(genres, list):
            return [g.get('name', '') for g in genres if isinstance(g, dict)]
        return []
    except:
        return []

def parse_cast(x, limit=5):
    """Extract top cast members"""
    try:
        cast = safe_parse_json(x)
        if isinstance(cast, list):
            return [c.get('name', '') for c in cast[:limit] if isinstance(c, dict)]
        return []
    except:
        return []

def parse_crew(x, role='Director'):
    """Extract specific crew members (e.g., Directors)"""
    try:
        crew = safe_parse_json(x)
        if isinstance(crew, list):
            return [c.get('name', '') for c in crew if c.get('job') == role]
        return []
    except:
        return []

def load_and_clean_data():
    """Load and clean the movie datasets"""
    print("Loading movies metadata...")
    movies_df = pd.read_csv(MOVIES_CSV, low_memory=False)
    
    print("Loading credits...")
    credits_df = pd.read_csv(CREDITS_CSV)
    
    # Parse JSON columns
    print("Parsing genres...")
    movies_df['genres'] = movies_df['genres'].apply(parse_genres)
    
    # Clean and normalize data
    print("Cleaning data...")
    movies_df['vote_average'] = pd.to_numeric(movies_df['vote_average'], errors='coerce').fillna(0)
    movies_df['rating'] = movies_df['vote_average']
    movies_df['release_date'] = movies_df['release_date'].fillna('Unknown')
    movies_df['overview'] = movies_df['overview'].fillna('No description available')
    movies_df['runtime'] = pd.to_numeric(movies_df['runtime'], errors='coerce').fillna(0)
    
    # Filter valid movies
    movies_df = movies_df[movies_df['title'].notna()].copy()
    movies_df = movies_df[movies_df['id'].notna()].copy()
    
    # Convert id to string
    movies_df['id'] = movies_df['id'].astype(str)
    credits_df['movie_id'] = credits_df['id'].astype(str)
    
    # Parse cast and crew
    print("Parsing cast and crew...")
    credits_df['cast_list'] = credits_df['cast'].apply(parse_cast)
    credits_df['directors'] = credits_df['crew'].apply(lambda x: parse_crew(x, 'Director'))
    
    # Merge datasets
    print("Merging datasets...")
    movies_df = movies_df.merge(
        credits_df[['movie_id', 'cast_list', 'directors']], 
        left_on='id', 
        right_on='movie_id', 
        how='left'
    )
    
    # Fill missing cast/directors
    movies_df['cast_list'] = movies_df['cast_list'].apply(lambda x: x if isinstance(x, list) else [])
    movies_df['directors'] = movies_df['directors'].apply(lambda x: x if isinstance(x, list) else [])
    
    print(f"Total movies processed: {len(movies_df)}")
    
    return movies_df

if __name__ == "__main__":
    df = load_and_clean_data()
    print("\nSample data:")
    print(df[['title', 'rating', 'genres', 'release_date']].head())
    print("\nData statistics:")
    print(df[['rating', 'runtime']].describe())