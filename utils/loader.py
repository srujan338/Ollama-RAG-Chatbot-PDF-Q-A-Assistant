import pypdf

def chunk_text(text, chunk_size=500, chunk_overlap=100):
    """Splits raw text strings into manageable chunks for vector spacing."""
    chunks = []
    words = text.split()
    current_chunk = []
    current_length = 0
    
    for word in words:
        current_chunk.append(word)
        current_length += len(word) + 1
        if current_length >= chunk_size:
            chunks.append(" ".join(current_chunk))
            overlap_words = current_chunk[-max(1, int(chunk_overlap/6)):]
            current_chunk = list(overlap_words)
            current_length = sum(len(w) + 1 for w in current_chunk)
            
    if current_chunk:
        chunks.append(" ".join(current_chunk))
    return chunks

def process_pdf_document(uploaded_file):
    """Parses an uploaded PDF file and returns segmented chunks with metadata."""
    documents = []
    metadatas = []
    ids = []
    
    pdf_reader = pypdf.PdfReader(uploaded_file)
    for i, page in enumerate(pdf_reader.pages):
        raw_text = page.extract_text()
        if raw_text and raw_text.strip():
            page_chunks = chunk_text(raw_text.strip())
            for j, chunk in enumerate(page_chunks):
                documents.append(chunk)
                metadatas.append({"page": i + 1})
                ids.append(f"doc_{uploaded_file.name}_p{i}_c{j}")
                
    return documents, metadatas, ids