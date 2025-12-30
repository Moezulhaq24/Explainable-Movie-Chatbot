from rdflib import Graph
from config import KG_PATH
import json

def execute_sparql(query: str):
    """Execute SPARQL query on knowledge graph"""
    try:
        print("Loading knowledge graph...")
        g = Graph()
        g.parse(KG_PATH, format='turtle')
        
        print("Executing SPARQL query...")
        results = []
        qres = g.query(query)
        
        for row in qres:
            record = {}
            for var, val in row.asdict().items():
                record[var] = str(val)
            results.append(record)
        
        print(f"Found {len(results)} results")
        return results
        
    except Exception as e:
        print(f"Error executing SPARQL: {e}")
        return []

def format_results(results):
    """Format results for display"""
    if not results:
        return "No results found."
    
    formatted = json.dumps(results, indent=2)
    return formatted

if __name__ == "__main__":
    # Test query
    test_query = """
PREFIX ex: <http://example.org/krr/>
SELECT ?title ?rating ?release_date WHERE {
  ?movie ex:title ?title .
  ?movie ex:rating ?rating .
  ?movie ex:release_date ?release_date .
  ?movie ex:hasGenre ?genre .
  FILTER(CONTAINS(LCASE(str(?genre)), "science fiction"))
  FILTER(?release_date >= "2010-01-01" && ?release_date <= "2020-12-31")
} ORDER BY DESC(?rating) LIMIT 5
    """
    
    results = execute_sparql(test_query)
    print("\nResults:")
    print(format_results(results))