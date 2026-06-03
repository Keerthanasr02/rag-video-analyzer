"use client";

import { useState } from "react";

export default function Home() {

  const [videoAUrl, setVideoAUrl] =
    useState("");

  const [videoBUrl, setVideoBUrl] =
    useState("");

  const [videoAData, setVideoAData] =
    useState<any>(null);

  const [videoBData, setVideoBData] =
    useState<any>(null);

  const [question, setQuestion] =
    useState("");

  const [answer, setAnswer] =
    useState("");

  const ingestVideo = async (
    videoId: string,
    url: string
  ) => {
    console.log("BUTTON CLICKED");
    console.log(videoId);
    console.log(url);
    try {

      const response =
        await fetch(
          "http://localhost:8000/ingest",
          {
            method: "POST",
            headers: {
              "Content-Type":
                "application/json",
            },
            body: JSON.stringify({
              video_id: videoId,
              url: url,
            }),
          }
        );

      const data =
        await response.json();

      if (videoId === "A") {
        setVideoAData(
          data.metadata
        );
      } else {
        setVideoBData(
          data.metadata
        );
      }

    } catch (error) {

      console.error(error);

      alert(
        "Failed to ingest video"
      );
    }
  };

  const askQuestion =
    async () => {

      try {

        const response =
          await fetch(
            "http://localhost:8000/chat",
            {
              method: "POST",
              headers: {
                "Content-Type":
                  "application/json",
              },
              body: JSON.stringify({
                question,
              }),
            }
          );

        const data =
          await response.json();

        setAnswer(
          data.answer
        );

      } catch (error) {

        console.error(error);

        alert(
          "Failed to get answer"
        );
      }
    };

  return (
    <main className="p-8">

      <h1 className="text-4xl font-bold mb-8">
        RAG Video Analyzer
      </h1>

      <div className="grid grid-cols-2 gap-6">

        {/* VIDEO A */}

        <div className="border rounded p-4">

          <h2 className="text-xl font-bold mb-4">
            Video A
          </h2>

          <input
            value={videoAUrl}
            onChange={(e) =>
              setVideoAUrl(
                e.target.value
              )
            }
            placeholder="Paste YouTube URL"
            className="border p-2 w-full mb-3"
          />

          <button
            onClick={() =>
              ingestVideo(
                "A",
                videoAUrl
              )
            }
            className="bg-blue-600 text-white px-4 py-2 rounded"
          >
            Ingest Video A
          </button>

          {videoAData && (

            <div className="mt-4 space-y-1">

              <p>
                <b>Title:</b>{" "}
                {videoAData.title}
              </p>

              <p>
                <b>Creator:</b>{" "}
                {videoAData.creator}
              </p>

              <p>
                <b>Views:</b>{" "}
                {videoAData.views}
              </p>

              <p>
                <b>Likes:</b>{" "}
                {videoAData.likes}
              </p>

              <p>
                <b>Comments:</b>{" "}
                {videoAData.comments}
              </p>

              <p>
                <b>Engagement:</b>{" "}
                {videoAData.engagement_rate}%
              </p>

            </div>
          )}
        </div>

        {/* VIDEO B */}

        <div className="border rounded p-4">

          <h2 className="text-xl font-bold mb-4">
            Video B
          </h2>

          <input
            value={videoBUrl}
            onChange={(e) =>
              setVideoBUrl(
                e.target.value
              )
            }
            placeholder="Paste YouTube URL"
            className="border p-2 w-full mb-3"
          />

          <button
            onClick={() =>
              ingestVideo(
                "B",
                videoBUrl
              )
            }
            className="bg-green-600 text-white px-4 py-2 rounded"
          >
            Ingest Video B
          </button>

          {videoBData && (

            <div className="mt-4 space-y-1">

              <p>
                <b>Title:</b>{" "}
                {videoBData.title}
              </p>

              <p>
                <b>Creator:</b>{" "}
                {videoBData.creator}
              </p>

              <p>
                <b>Views:</b>{" "}
                {videoBData.views}
              </p>

              <p>
                <b>Likes:</b>{" "}
                {videoBData.likes}
              </p>

              <p>
                <b>Comments:</b>{" "}
                {videoBData.comments}
              </p>

              <p>
                <b>Engagement:</b>{" "}
                {videoBData.engagement_rate}%
              </p>

            </div>
          )}
        </div>
      </div>

      {/* CHAT */}

      <div className="border rounded p-4 mt-8">

        <h2 className="text-xl font-bold mb-4">
          Chat
        </h2>

        <input
          value={question}
          onChange={(e) =>
            setQuestion(
              e.target.value
            )
          }
          placeholder="Ask a question..."
          className="border p-2 w-full"
        />

        <button
          onClick={askQuestion}
          className="mt-3 bg-black text-white px-4 py-2 rounded"
        >
          Send
        </button>

        {answer && (

          <div className="mt-6 p-4 border rounded">

            <h3 className="font-bold mb-2">
              Response
            </h3>

            <p>
              {answer}
            </p>

          </div>
        )}
      </div>

    </main>
  );
}