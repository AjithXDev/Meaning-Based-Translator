from langchain_ollama import OllamaEmbeddings
from langchain_qdrant import QdrantVectorStore
from model import ask_models
from qdrant_client import QdrantClient



COLLECTION_NAME = "" # collection name


def get_vector(urls, api):
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    client = QdrantClient(url=urls, api_key=api)
    qdrant = QdrantVectorStore(
    client=client,
    collection_name=COLLECTION_NAME,
    embedding=embeddings,
    )
    return qdrant


def retrieve_context(question, qdrant):
    docs = qdrant.similarity_search(question, k=2)
    return "\n\n".join(doc.page_content for doc in docs)


def build_prompt(context, question):
    return f"""
You are a language meaning assistant.

Use ONLY the information provided in the context below.
Do not add new meanings or assumptions.

Context:
{context}

User Sentence:
{question}

Explain the sentence in this format:
1. Sentence
2. Direct Translation
3. Actual Meaning
4. Correct Translation


If not found, say:
"மொழிபெயர்ப்பு கிடைக்கவில்லை"

Answer:
"""
def translate_sentence(question, qdrant):
    context = retrieve_context(question, qdrant)
    if not context:
        return "மொழிபெயர்ப்பு கிடைக்கவில்லை"

    prompt = build_prompt(context, question)
    return ask_models(prompt)

if __name__ == "__main__":
    qdrant = get_vector(
        urls="", #url
        api="" # api
    )

    question = input("Enter sentence: ")
    answer = translate_sentence(question, qdrant)

    print("\n--- FINAL ANSWER ---")
    print(answer)
