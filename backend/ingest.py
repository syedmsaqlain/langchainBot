from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.docstore.document import Document
import os

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)

# Load all .txt files from ../data
docs = []
data_path = os.path.join(os.path.dirname(__file__), "..", "data")
for fname in os.listdir(data_path):
    if fname.endswith(".txt"):
        with open(os.path.join(data_path, fname), "r", encoding="utf-8") as f:
            raw_text = f.read()
            chunks = text_splitter.split_text(raw_text)
            docs.extend([Document(page_content=chunk) for chunk in chunks])

db = FAISS.from_documents(docs, embeddings)
db.save_local("vectorstore")
print("Vectorstore built and saved!")
