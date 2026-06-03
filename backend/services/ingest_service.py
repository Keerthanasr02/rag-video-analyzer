from services.youtube_service import get_metadata
from services.transcript_service import get_transcript
from services.vector_service import store_chunks

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


def ingest_video(
    video_id,
    url
):

    metadata = get_metadata(
        url
    )

    transcript = get_transcript(
        url
    )

    splitter = (
        RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )
    )

    chunks = splitter.split_text(
        transcript
    )

    store_chunks(
        chunks,
        video_id,
        metadata
    )

    return {
        "metadata": metadata,
        "chunks": len(chunks)
    }