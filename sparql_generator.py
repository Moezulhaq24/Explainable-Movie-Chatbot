from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from config import GROQ_API_KEY, LLM_MODEL, RDF_NAMESPACE

SPARQL_GENERATION_PROMPT = """You are an expert SPARQL query generator for a movie knowledge graph.

RDF STRUCTURE:
- Namespace: {namespace}
- Each movie is: ex:movie_<ID>
- Predicates available:
  * ex:title - Movie title (string)
  * ex:rating - Rating 0-10 (float)
  * ex:release_date - Release date (string, format: YYYY-MM-DD)
  * ex:hasGenre - Genre name (string literal, e.g., "Action", "Thriller")
  * ex:description - Plot overview (string)
  * ex:runtime - Duration in minutes (integer)
  * ex:stars - Actor name (string)
  * ex:directedBy - Director name (string)

CRITICAL RULES:
1. Genres are LITERAL STRINGS, not entities. Use: FILTER(CONTAINS(LCASE(str(?genre)), "action"))
2. Always use LIMIT 10 unless user specifies otherwise
3. Use LCASE() for case-insensitive matching
4. For rating filters: FILTER(?rating > 7.5)
5. For date filters: FILTER(CONTAINS(str(?date), "2020"))
6. Always include ?title in SELECT for readability

EXAMPLES:

WRONG: ?movie ex:hasGenre ex:Thriller .
CORRECT: ?movie ex:hasGenre ?genre . FILTER(CONTAINS(LCASE(str(?genre)), "thriller"))

WRONG: FILTER(?rating = "high")
CORRECT: FILTER(?rating > 7.5)

User Question: {question}

Generate ONLY the SPARQL query. No explanation, no markdown, just the query.
"""

def generate_sparql(question: str) -> str:
    """Generate SPARQL query from natural language question"""
    try:
        llm = ChatGroq(
            temperature=0,
            model_name=LLM_MODEL,
            groq_api_key=GROQ_API_KEY
        )
        
        prompt = ChatPromptTemplate.from_template(SPARQL_GENERATION_PROMPT)
        
        chain = prompt | llm
        
        response = chain.invoke({
            "namespace": RDF_NAMESPACE,
            "question": question
        })
        
        query = response.content.strip()
        
        # Clean up the query
        query = query.replace("```sparql", "").replace("```", "").strip()
        
        return query
        
    except Exception as e:
        print(f"Error generating SPARQL: {e}")
        return None

if __name__ == "__main__":
    # Test
    test_questions = [
        "Show me thriller movies with ratings above 7.5",
        "Find action movies from 2020",
        "What is the rating of Inception?"
    ]
    
    for q in test_questions:
        print(f"\nQuestion: {q}")
        query = generate_sparql(q)
        print(f"Generated SPARQL:\n{query}\n")