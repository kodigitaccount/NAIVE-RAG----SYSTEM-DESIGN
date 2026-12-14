# MAXPRIME AI — Complete RAG + Streamlit

# LIVE VIDEO RECORDING -- https://drive.google.com/drive/folders/1roEfJLmx0seFnKhzeOGKubd8ZXZqddCA?usp=drive_link

## Features
- Streamlit chat UI and document management
- Upload TXT, PDF, DOCX
- Recursive chunking and `all-MiniLM-L6-v2` embeddings
- SQLite storage
- Hybrid retrieval (cosine similarity + simple keyword overlap)
- Local Ollama generation OR cloud OpenAI-compatible API generation

## Local Windows setup
Install Python 3.10/3.11, VS Code and Ollama. In CMD at project root:

```bat
py -m venv venv
venv\\Scripts\\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
ollama pull llama3.2:3b
streamlit run streamlit_app.py
```

Choose **Ollama (local)** in the sidebar. Upload a TXT/PDF/DOCX in Manage documents, process it, then ask questions.

## Cloud deployment (Streamlit Community Cloud)
A cloud app cannot access Ollama running on your personal PC's `localhost`. Use a hosted API in cloud mode.

1. Push this project to GitHub (do not commit `.streamlit/secrets.toml`).
2. Visit https://share.streamlit.io/ and deploy the repository.
3. Set main file path to `streamlit_app.py`.
4. In Streamlit app Settings → Secrets, add:

```toml
OPENAI_API_KEY = "your-provider-api-key"
OPENAI_MODEL = "gpt-4o-mini"
```

For a compatible provider endpoint, optionally add `OPENAI_BASE_URL`. The provider must support the OpenAI Chat Completions API. API usage may cost money.

## Git commands
```bat
git init
git add .
git commit -m "Initial RAG Streamlit app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

## Notes
- First startup downloads the embedding model and may be slow.
- Streamlit Cloud has CPU, memory and runtime limits.
- Streamlit Cloud local disk is ephemeral; indexed SQLite data and uploaded files may be lost on restart/redeploy. Use managed persistent storage for a real multi-user production system.
- The included HR policy is fictional demonstration content.
- Keyword overlap is a simple baseline, not BM25. Hybrid weights require evaluation.
- This is a learning prototype, not production-ready. Add authentication, authorization, durable storage, monitoring, evaluation, and security review before real enterprise use.
