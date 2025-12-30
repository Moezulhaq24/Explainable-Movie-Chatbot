import streamlit as st
from sparql_generator import generate_sparql
from kg_executor import execute_sparql
from rag_retriever import retrieve_context
from answer_generator import generate_answer

# Page config
st.set_page_config(
    page_title="Movie Chatbot",
    page_icon="🎬",
    layout="wide"
)

# Title
st.title("🎬 Explainable Movie Chatbot")
st.markdown("*Powered by Knowledge Graphs + RAG + LLM*")

# Sidebar
with st.sidebar:
    st.header("About")
    st.markdown("""
    This chatbot combines:
    - **Knowledge Graphs** for verified facts
    - **RAG** for contextual information
    - **LLM** for natural explanations
    
    Ask questions about:
    - Movie recommendations
    - Ratings and reviews
    - Genre-based searches
    - Movie comparisons
    """)
    
    st.header("Examples")
    st.code("Show me thriller movies with ratings above 7.5")
    st.code("What is the rating of Inception?")
    st.code("Find action movies from 2015")

# Main interface
question = st.text_input(
    "Ask me anything about movies:",
    placeholder="e.g., Show me comedy movies with high ratings"
)

if st.button("Ask", type="primary"):
    if not question:
        st.warning("Please enter a question!")
    else:
        with st.spinner("😭 Thinking..."):
            try:
                # Step 1: Generate SPARQL
                with st.status("Generating query...") as status:
                    sparql_query = generate_sparql(question)
                    if sparql_query:
                        status.update(label="✓ Query generated", state="complete")
                    else:
                        st.error("Failed to generate query")
                        st.stop()
                
                # Step 2: Execute SPARQL
                with st.status("Querying knowledge graph...") as status:
                    facts = execute_sparql(sparql_query)
                    status.update(label=f"✓ Found {len(facts)} results", state="complete")
                
                # Step 3: Retrieve context
                with st.status("Retrieving context...") as status:
                    context = retrieve_context(question)
                    status.update(label="✓ Context retrieved", state="complete")
                
                # Step 4: Generate answer
                with st.status("Generating answer...") as status:
                    answer = generate_answer(question, facts, context)
                    status.update(label="✓ Answer ready", state="complete")
                
                # Display answer
                st.markdown("---")
                st.markdown(answer)
                
                # Show technical details in expander
                with st.expander("🤖 View Technical Details"):
                    st.subheader("Generated SPARQL Query")
                    st.code(sparql_query, language="sparql")
                    
                    st.subheader("Verified Facts")
                    st.json(facts[:5])  # Show first 5
                    
                    st.subheader("Retrieved Context (Preview)")
                    st.text(context[:500] + "...")
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.exception(e)

# Footer
st.markdown("---")
st.markdown("Developed by MOEZ UL HAQ and MUHAMMAD EHTISHAM with slight work of FRAZ RASOOL. © 2025")