import os

def build_prompt(question,context):
    return f"""Answer using ONLY the supplied context. Read every context section.
If the answer is present, state it directly. Do not guess or invent facts.
If it is absent, say: I don't have enough information in the provided documents.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:"""

def generate_answer(question,context,provider="Ollama (local)",model="llama3.2:3b"):
    if not context.strip():
        return "I don't have enough information in the provided documents."
    prompt=build_prompt(question,context)
    if provider=="Ollama (local)":
        import ollama
        result=ollama.generate(model=model,prompt=prompt,options={"temperature":0})
        return result["response"].strip()
    from openai import OpenAI
    key=os.getenv("OPENAI_API_KEY")
    if not key: raise RuntimeError("Configure OPENAI_API_KEY in Streamlit secrets.")
    client=OpenAI(api_key=key,base_url=os.getenv("OPENAI_BASE_URL") or None)
    result=client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL","gpt-4o-mini"),temperature=0,
        messages=[{"role":"user","content":prompt}])
    return result.choices[0].message.content.strip()
