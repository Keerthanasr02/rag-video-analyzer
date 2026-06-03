from services.vector_service import search_chunks
from services.metadata_service import get_video_metadata

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)


def answer_question(question):

    q = question.lower()

    # Metadata Questions

    if "creator" in q:

        video_id = "A" if "video a" in q else "B"

        metadata = get_video_metadata(
            video_id
        )

        return (
            f"The creator of Video {video_id} "
            f"is {metadata['creator']}"
        )

    if "engagement rate" in q:

        video_id = "A" if "video a" in q else "B"

        metadata = get_video_metadata(
            video_id
        )

        return (
            f"The engagement rate of "
            f"Video {video_id} is "
            f"{metadata['engagement_rate']}%"
        )
    
    if "views" in q:

        video_id = "A" if "video a" in q else "B"

        metadata = get_video_metadata(
            video_id
        )

        return (
            f"Video {video_id} has "
            f"{metadata['views']} views"
        )
    
    if "likes" in q:

        video_id = "A" if "video a" in q else "B"

        metadata = get_video_metadata(
            video_id
        )

        return (
            f"Video {video_id} has "
            f"{metadata['likes']} likes"
        )
    
    if "comments" in q:

        video_id = "A" if "video a" in q else "B"

        metadata = get_video_metadata(
            video_id
        )

        return (
            f"Video {video_id} has "
            f"{metadata['comments']} comments"
        )

    if "compare" in q:

        a = get_video_metadata("A")
        b = get_video_metadata("B")

        return f"""
Video A:
Title: {a['title']}
Creator: {a['creator']}
Engagement Rate: {a['engagement_rate']}%

Video B:
Title: {b['title']}
Creator: {b['creator']}
Engagement Rate: {b['engagement_rate']}%
"""

    # Content Questions

    results = search_chunks(
        question,
        top_k=5
    )

    context = "\n".join(
        results["documents"][0]
    )

    prompt = f"""
Use ONLY this context.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(
        prompt
    )

    return response.content