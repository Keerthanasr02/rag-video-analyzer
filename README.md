# RAG Video Analyzer

## Overview

A Full Stack RAG (Retrieval-Augmented Generation) chatbot that analyzes YouTube videos, extracts metadata and transcripts, stores transcript embeddings in ChromaDB, and allows creators to compare videos through a conversational interface.

## Features

* Video URL ingestion
* Metadata extraction
* Engagement rate calculation
* Transcript extraction
* Chunking and embedding generation
* ChromaDB vector storage
* Retrieval-Augmented Generation (RAG)
* Video comparison
* Conversational memory across chat turns
* FastAPI backend
* Next.js frontend

## Architecture

Frontend (Next.js)

↓

FastAPI Backend

↓

LangChain Components

↓

ChromaDB

↓

Groq (Llama 3.3 70B)

## Tech Stack

### Frontend

* Next.js
* React
* Tailwind CSS

### Backend

* FastAPI
* Python

### RAG

* LangChain
* ChromaDB
* Sentence Transformers

### LLM

* Groq
* Llama 3.3 70B

### Video Processing

* yt-dlp
* youtube-transcript-api

Environment Variables

Create a .env file inside the backend/ folder:

GROQ_API_KEY=your_api_key_here

## Setup

### Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app:app --reload
```

### Frontend

```bash
cd frontend

npm install

npm run dev
```

## Sample Questions

* Who is the creator of Video A?
* What is the engagement rate of Video B?
* Compare Video A and Video B.
* What does Video B teach?
* Suggest improvements for Video B.

## Scalability

* Open-source embeddings reduce inference costs.
* ChromaDB used for development.
* Can migrate to Pinecone or Qdrant in production.
* FastAPI supports horizontal scaling.
* Transcript chunking minimizes token usage.

Demo Flow
Paste two YouTube video URLs.
Click "Ingest Video A" and "Ingest Video B".
Metadata and engagement statistics are extracted.
Ask questions in the chat interface.
The RAG system retrieves transcript chunks from ChromaDB and generates contextual answers using Groq.