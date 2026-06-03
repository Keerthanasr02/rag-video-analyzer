import yt_dlp


def get_metadata(url):

    with yt_dlp.YoutubeDL(
        {
            "quiet": True,
            "skip_download": True
        }
    ) as ydl:

        info = ydl.extract_info(
            url,
            download=False
        )

    views = info.get("view_count") or 0
    likes = info.get("like_count") or 0
    comments = info.get("comment_count") or 0

    engagement_rate = 0

    if views > 0:
        engagement_rate = (
            (likes + comments)
            / views
        ) * 100

    return {
        "title": info.get("title"),
        "creator": info.get("uploader"),

        "views": views,
        "likes": likes,
        "comments": comments,

        "duration": info.get("duration"),

        "engagement_rate":
            round(engagement_rate, 2)
    }