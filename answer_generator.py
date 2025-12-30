from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from config import GROQ_API_KEY, LLM_MODEL

ANSWER_GENERATION_PROMPT = """You are an expert film analyst creating professional, engaging movie reviews and recommendations.

USER QUESTION: {question}

VERIFIED FACTS (from Knowledge Graph):
{facts}

ADDITIONAL CONTEXT (from Movie Database):
{context}

Create a comprehensive, well-formatted response using this structure:

**VERDICT**
[One powerful sentence summarizing the answer]

**THE RATING**
[Explain the ratings with specific numbers]

**WHY THIS RATING?**
✓ [Key strengths]
✗ [Any weaknesses or caveats]

**HOW DOES IT COMPARE?**
[Compare to similar movies if relevant]

**SHOULD YOU WATCH IT?**
[Clear recommendation]

**KEY TAKEAWAY**
[Final memorable summary]

Use markdown formatting. Be specific, honest, and engaging. Base everything on the provided facts and context.
"""

def generate_answer(question: str, facts: list, context: str) -> str:
    """Generate final answer using LLM"""
    try:
        llm = ChatGroq(
            temperature=0.7,
            model_name=LLM_MODEL,
            groq_api_key=GROQ_API_KEY
        )
        
        prompt = ChatPromptTemplate.from_template(ANSWER_GENERATION_PROMPT)
        
        chain = prompt | llm
        
        # Format facts
        facts_str = "\n".join([str(f) for f in facts]) if facts else "No specific facts found."
        
        response = chain.invoke({
            "question": question,
            "facts": facts_str,
            "context": context
        })
        
        return response.content
        
    except Exception as e:
        print(f"Error generating answer: {e}")
        return "Sorry, I couldn't generate an answer at this time."

if __name__ == "__main__":
    # Test
    test_question = "Show me thriller movies with high ratings"
    test_facts = [
        {"title": "The Shining", "rating": "8.4"},
        {"title": "Psycho", "rating": "8.5"}
    ]
    test_context = "The Shining is a psychological horror masterpiece..."
    
    answer = generate_answer(test_question, test_facts, test_context)
    print(answer)