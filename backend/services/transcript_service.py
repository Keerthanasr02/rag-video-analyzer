from youtube_transcript_api import (
    YouTubeTranscriptApi
)

import re


def get_transcript(url):

    match = re.search(
        r"v=([^&]+)",
        url
    )

    if not match:
        raise Exception(
            "Invalid URL"
        )

    video_id = match.group(1)

    api = YouTubeTranscriptApi()

    transcript = api.fetch(
        video_id
    )

    text = " ".join(
        snippet.text
        for snippet in transcript
    )

    return text