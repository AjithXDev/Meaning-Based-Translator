import json
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams


COLLECTION_NAME = ""  # collection Name


def loaddata():
    with open(r" ", "r", encoding="utf-8") as f: # file path
        data = json.load(f)

    documents = []
    for i in data:
        doc = Document(
            page_content=f"""
Sentence: {i['sentence']}
Direct Translation: {i['direct_translation']}
Correct Translation: {i['correct_translation']}
Actual Meaning: {i['actual_meaning']}
Simple Version: {i['simple_version']}
""".strip(),
            metadata={
                "type": "lost-meaning",
                "source": "Data_Meaning.json"
            }
        )
        documents.append(doc)

    return documents


def vectorstore(url, api_key):
  
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    client = QdrantClient(url=url, api_key=api_key)
    exist_collections = [c.name for c in client.get_collections().collections]

    if COLLECTION_NAME not in exist_collections:
        client.create_collection(
    collection_name=COLLECTION_NAME,
    vectors_config=VectorParams(size=768, distance=Distance.COSINE),
        )
    else:
        print("Collection exist")

    qdrant = QdrantVectorStore(
    client=client,
    collection_name=COLLECTION_NAME,
    embedding=embeddings,
    )

    return qdrant



def injectdata(url, api_key, start, end, batchsize=90):
    documents = loaddata()
    print(f"Loaded {len(documents)} documents")

    qdrant = vectorstore(url, api_key)
    print("Connected to Qdrant")

    for i in range(start, min(end, len(documents)), batchsize):
        batch = documents[i:i + batchsize]
        qdrant.add_documents(batch)
        print(f"Injected documents {i} to {i + len(batch)}")

    print(" Selected documents successfully uploaded to Qdrant")


if __name__ == "__main__":
    qdranturl = "" # qdrant url
    qdrantapikey = "" # qdrant api

    startchunk = int(input("Enter start index: "))
    endchunk = int(input("Enter end index: "))

    injectdata(
        url=qdranturl,
        api_key=qdrantapikey,
        start=startchunk,
        end=endchunk,
        batchsize=40
    )
