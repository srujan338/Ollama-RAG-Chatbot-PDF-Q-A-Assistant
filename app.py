import streamlit as st
import pandas as pd
from rapidfuzz import process, fuzz

st.set_page_config(page_title="CSV QA Chatbot", page_icon="📊", layout="wide")
st.title("📊 Structured CSV Question-Answering Chatbot")
st.write("Upload a QA spreadsheet (.csv) to instantly query your pre-defined knowledge database.")

# --- STEP 1: SIDEBAR CSV UPLOADER ---
with st.sidebar:
    st.header("📋 Knowledge Base Upload")
    uploaded_file = st.file_uploader("Upload your Question-Answer CSV file", type=["csv"])
    
    if uploaded_file is not None:
        try:
            # Load the CSV file into a Pandas DataFrame
            df = pd.read_csv(uploaded_file)
            
            # Standardize column naming to avoid user spelling mistakes in headers
            df.columns = [col.strip().capitalize() for col in df.columns]
            
            # Validation check to ensure required columns exist
            if "Question" in df.columns and "Answer" in df.columns:
                st.session_state.qa_data = df
                st.success(f"🎯 Successfully loaded {len(df)} QA pairs!")
            else:
                st.error("⚠️ Invalid CSV structure! Make sure your file has a 'Question' column and an 'Answer' column.")
        except Exception as e:
            st.error(f"Error reading CSV: {e}")

# --- STEP 2: CHAT INTERFACE INITIALIZATION ---
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hello! Upload your QA CSV file in the sidebar, and I will instantly look up answers to your inquiries."}]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- STEP 3: LOGIC INTELLIGENT SEARCH ENGINE ---
if prompt := st.chat_input("Ask a question found in your database spreadsheet..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        if "qa_data" not in st.session_state:
            response = "⚠️ Please upload your Question-Answer CSV dataset in the sidebar first."
        else:
            with st.spinner("Scanning database records..."):
                df = st.session_state.qa_data
                existing_questions = df["Question"].tolist()
                
                # Perform a fuzzy match search across all questions in the spreadsheet
                # score_cutoff=50 ensures we don't return random garbage if the question is totally off-topic
                match_result = process.extractOne(
                    prompt, 
                    existing_questions, 
                    scorer=fuzz.token_set_ratio, 
                    score_cutoff=50
                )
                
                if match_result:
                    matched_question, score, index = match_result
                    # Extract the corresponding row from the Answer column
                    retrieved_answer = df.iloc[index]["Answer"]
                    
                    response = (
                        f"**Matched Database Question:** *\"{matched_question}\"* (Confidence: {int(score)}%)\n\n"
                        f"👉 **Answer:** {retrieved_answer}"
                    )
                else:
                    response = "❌ I couldn't find a sufficiently matching question in the uploaded spreadsheet database. Please check your phrasing or look at the sheet entries."
                    
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})
