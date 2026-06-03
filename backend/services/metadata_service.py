import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    "video_chunks"
)

def get_video_metadata(video_id):

    result = collection.get(
        where={
            "video_id": video_id
        },
        limit=1
    )

    if not result["metadatas"]:
        return None

    return result["metadatas"][0]