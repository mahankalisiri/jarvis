# Jarvis AI

## Setup
1. Additional Requirements:
   - Python 3.9+ recommended.
   - C++ Build Tools (for building non-prebuilt wheels if necessary).

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running
1. Start the application:
   ```bash
   streamlit run app.py
   ```

2. First Run:
   - Enter your Pinecone API Key.
   - Enter Environment (e.g., `us-east-1`).
   - Enter Index Name (default: `jarvis-kb`).
   - Click "Initialize Jarvis".
   - **Note**: The first initialization will download the Llama 2 model (approx 3GB), which may take time.

## Features
- RAG (Retrieval Augmented Generation) using Pinecone.
- Local LLM execution via `ctransformers` (Llama 2 Quantized).
- Chat interface.
