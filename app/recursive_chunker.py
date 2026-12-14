from langchain_text_splitters import RecursiveCharacterTextSplitter

def recursive_split_text(text, chunk_size=700, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap,
        separators=["\\n\\n", "\\n", ". ", " ", ""]
    )
    return splitter.split_text(text) if text.strip() else []
