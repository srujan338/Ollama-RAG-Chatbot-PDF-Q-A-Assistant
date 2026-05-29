import re

def clean_extracted_answer(raw_text):
    """Isolates the absolute first complete answer or punchline found in a text chunk."""
    # Step 1: Clean out system page or title strings if any remain
    text = re.sub(r'Chatbot Casual QA.*|High Token Volume.*', '', raw_text, flags=re.IGNORECASE).strip()
    
    # Step 2: Look for 'A:' or 'Answer:' patterns
    match = re.search(r'(?:A|Answer):\s*(.*)', text, re.IGNORECASE)
    if match:
        text = match.group(1).strip()
    
    # Step 3: Stop things from bleeding together. 
    # If a new question indicator (Q:) or independent topics appear right after, cut it off.
    text = re.split(r'\s+Q[:\s]|\s+Question[:\s]|\s+If you want', text, flags=re.IGNORECASE)[0]
    
    # Step 4: Final strip-down of dangling quotes or trailing spaces
    return text.strip(" .\"'")

def query_vector_database(prompt, collection):
    """Queries the ChromaDB workspace and filters out bleeding text blocks."""
    try:
        results = collection.query(query_texts=[prompt], n_results=1)
        if results and results['documents'] and results['documents'][0]:
            best_match = results['documents'][0][0]
            
            # Execute our sharp string separation check
            human_answer = clean_extracted_answer(best_match)
            
            if human_answer:
                return human_answer, True
                
    except Exception as e:
        return f"Search engine failure: {e}", False
    return "I searched the local index records but couldn't formulate a precise response.", False