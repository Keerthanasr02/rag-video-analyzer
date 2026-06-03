import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="video_chunks"
)

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


def store_chunks(
    chunks,
    video_id,
    metadata
):

    embeddings = embedding_model.encode(
        chunks
    ).tolist()

    ids = [
        f"{video_id}_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {
            "video_id": video_id,
            "chunk_id": i,

            "title": metadata["title"],
            "creator": metadata["creator"],

            "views": metadata["views"],
            "likes": metadata["likes"],
            "comments": metadata["comments"],

            "engagement_rate":
                metadata["engagement_rate"]
        }
        for i in range(len(chunks))
    ]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )


def search_chunks(
    query,
    top_k=5
):

    query_embedding = (
        embedding_model
        .encode(query)
        .tolist()
    )

    results = collection.query(
        query_embeddings=[
            query_embedding
        ],
        n_results=top_k
    )

    return results