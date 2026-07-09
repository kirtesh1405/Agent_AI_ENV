import os
from dotenv import load_dotenv
from langchain_community.embeddings import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import OpenAI
from langchain.text_splitter import CharacterTextSplitter
from langchain.chains import RetrievalQA
from utils.pdf_utils import extract_text_from_pdf

load_dotenv()

DATA_FOLDER = "data"
VECTOR_FOLDER = "vectorstore"
os.makedirs(VECTOR_FOLDER, exist_ok=True)

# ✅ Return list of vectorized FAISS folders
def get_available_files():
    if not os.path.exists(VECTOR_FOLDER):
        return []

    return sorted([
        name for name in os.listdir(VECTOR_FOLDER)
        if os.path.isdir(os.path.join(VECTOR_FOLDER, name))
        and os.path.exists(os.path.join(VECTOR_FOLDER, name, "index.faiss"))
        and os.path.exists(os.path.join(VECTOR_FOLDER, name, "index.pkl"))
    ])

# ✅ Extract and embed PDF to FAISS vector store
def build_vectorstore(filename):
    filepath = os.path.join(DATA_FOLDER, filename)

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"{filename} not found in /data folder.")

    text = extract_text_from_pdf(filepath)

    if not text or text.strip() == "":
        raise ValueError("No readable text extracted from PDF.")

    splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks = splitter.split_text(text)

    if not chunks:
        raise ValueError("No valid chunks created. Possibly empty PDF.")

    embeddings = OpenAIEmbeddings()
    db = FAISS.from_texts(chunks, embeddings)

    save_path = os.path.join(VECTOR_FOLDER, filename)
    db.save_local(save_path)
    return f"✅ Vector DB created for: {filename}"

# ✅ Answer query with FAISS + RAG using LLM
def run_rag_query(query, filename, threshold=0.7, temperature=0.7, max_tokens=500):
    db_path = os.path.join(VECTOR_FOLDER, filename)

    if not os.path.exists(db_path):
        return "❌ Vector DB not found. Process the file first."

    db = FAISS.load_local(
        db_path,
        OpenAIEmbeddings(),
        allow_dangerous_deserialization=True
    )

    # Preview similarity scores (for debug)
    results = db.similarity_search_with_score(query, k=5)
    filtered = [doc for doc, score in results if score >= threshold]

    if not filtered:
        return "⚠️ No content matched your similarity threshold. Try reducing it or rephrasing."

    retriever = db.as_retriever(search_kwargs={"score_threshold": threshold})
    llm = OpenAI(temperature=temperature, max_tokens=max_tokens)

    rag_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)

    try:
        result = rag_chain.invoke({"query": query})
        return result
    except Exception as e:
        return f"❌ LLM error: {str(e)}"
