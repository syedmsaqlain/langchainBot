from langchain.chains import ConversationalRetrievalChain
#from langchain.vectorstores import FAISS
#from langchain.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

# Load embeddings
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
if embeddings:
    print("✅ Embeddings have been loaded")
else:
    print("⚠️ Issue with Embeddings")

# Load vectorstore
vectorstore = FAISS.load_local("vectorstore", embeddings, allow_dangerous_deserialization=True)
if vectorstore:
    print("✅ Vectorstore has been loaded")
else:
    print("⚠️ Issue with vectorstore")

# Use Gemini 2.5 Pro
google_api_key = os.getenv("GOOGLE_API_KEY")

if google_api_key:
    print("[INFO] Using Google API Key from environment.")
    llm = ChatGoogleGenerativeAI(
        #model="gemini-2.5-pro",
        model="gemini-2.5-flash-lite",
        temperature=0,
        google_api_key=google_api_key
    )
else:
    print("❌ API Error: GOOGLE_API_KEY not found")
    llm = None

# Create Conversational RetrievalQA chain (with memory support)
if llm and vectorstore:
    rag_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever()
    )
    print("✅ Conversational RAG chain created")
else:
    rag_chain = None
