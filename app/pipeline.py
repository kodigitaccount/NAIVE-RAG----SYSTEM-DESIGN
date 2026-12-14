
import io
from pathlib import Path

from pypdf import PdfReader

from app.recursive_chunker import recursive_split_text
from app.embedding_generator import generate_embeddings
from app.vector_store import replace_document
from app.retrieval import hybrid_search
from app.llm import generate_answer


# --------------------------------------------------
# 1. DOCUMENT TEXT EXTRACTION
# --------------------------------------------------

def extract_text(name, data):

    ext = Path(name).suffix.lower()

    # Extract text from TXT files
    if ext == ".txt":

        return data.decode(
            "utf-8",
            errors="replace"
        )

    # Extract text from PDF files
    elif ext == ".pdf":

        pdf = PdfReader(io.BytesIO(data))

        extracted_text = "\n".join(
            page.extract_text() or ""
            for page in pdf.pages
        )

        return extracted_text

    # Extract text from DOCX files
    elif ext == ".docx":

        try:
            from docx import Document

            document = Document(io.BytesIO(data))

            extracted_text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

            return extracted_text

        except (ImportError, OSError) as exc:

            raise ValueError(
                "DOCX processing is unavailable because "
                "Windows blocked the lxml dependency. "
                "Please upload a TXT or PDF file instead."
            ) from exc

    else:

        raise ValueError(
            "Supported file formats: TXT, PDF and DOCX."
        )


# --------------------------------------------------
# 2. DOCUMENT INGESTION PIPELINE
# --------------------------------------------------

def ingest(name, data):

    # Extract text
    text = extract_text(name, data)

    if not text.strip():

        raise ValueError(
            "No readable text found in the uploaded document."
        )

    # Split text into chunks
    chunks = recursive_split_text(text)

    if not chunks:

        raise ValueError(
            "No text chunks were generated."
        )

    # Generate embeddings
    vectors = generate_embeddings(chunks)

    # Store chunks and embeddings
    replace_document(name, chunks, vectors)

    return len(chunks)


# --------------------------------------------------
# 3. RAG QUESTION-ANSWERING PIPELINE
# --------------------------------------------------

def ask(question, provider, top_k=4, model="llama3.2:3b"):

    # Retrieve relevant document chunks
    results = hybrid_search(question, top_k)

    # Handle empty retrieval results
    if not results:

        return (
            "I could not find relevant information "
            "in the uploaded documents."
        ), results

    # Prepare context for the LLM
    context = "\n\n".join(
        f"Source: {result['source']}\n"
        f"{result['content']}"
        for result in results
    )

    # Generate answer using the LLM
    answer = generate_answer(
        question,
        context,
        provider,
        model
    )

    return answer, results
