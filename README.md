#  English → Tamil Meaning Translator (RAG)

A meaning-based English to Tamil translation system built using Retrieval-Augmented Generation (RAG). This project focuses on providing correct and context-aware Tamil translations for English sentences and idioms instead of literal word-by-word translation.

##  Key Features

- Meaning-based Tamil translation
- Handles English idioms and expressions
- Context-aware translation using vector search
- Clean and simple Streamlit UI
- Line-by-line structured output
- Uses modern LLM and vector database

##  Technology Stack

- Python
- Streamlit (User Interface)
- Qdrant (Vector Database)
- LangChain (RAG Pipeline)
- Groq LLM (LLaMA 3.3)
- Ollama Embeddings



##  How the System Works

1. User enters an English sentence
2. Sentence is converted into embeddings
3. Relevant meanings are retrieved from Qdrant
4. Retrieved context is sent to the LLM
5. The system generates:
   - Sentence
   - Direct Translation
   - Actual Meaning
   - Correct Tamil Translation

##  How to Run the Project

Step 1: Install dependencies  
pip install -r requirements.txt

Step 2: Upload data to Qdrant  
python Rag/load.py

Step 3: Run the Streamlit app  
streamlit run Rag/app.py



##  Use Cases

- Language learning
- Tamil NLP research
- Meaning-aware translation systems
- Academic and final year projects

##  Notes

- API keys are not included in this repository
- Add your keys using environment variables or a .env file
- Ensure Qdrant service is running before uploading data

##  Future Enhancements

- Larger dataset with more idioms
- Voice-based input
- Improved UI
- Cloud deployment


