from fastapi import FastAPI
from pydantic import BaseModel
from chain import rag_chain
from rules import check_rules
from fastapi.middleware.cors import CORSMiddleware
from langdetect import detect_langs
import requests
import traceback

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],
)

class Query(BaseModel):
    question: str

chat_history = []

# ---------------- Translation ----------------
def translate(text: str, target_lang: str = "en") -> str:
    if not text.strip():
        return text
    url = "https://libretranslate.com/translate"
    payload = {"q": text, "source": "auto", "target": target_lang, "format": "text"}
    try:
        response = requests.post(url, data=payload, timeout=10)
        resp_json = response.json()
        return resp_json.get("translatedText", text)
    except Exception as e:
        print("Translation failed:", e)
        return text

# ---------------- Safe language detection ----------------
def safe_detect(text: str) -> str:
    try:
        langs = detect_langs(text)
        if langs[0].prob > 0.8:
            return langs[0].lang
        return "en"
    except:
        return "en"

# ---------------- Process query ----------------
def process_text_query(user_text: str, user_lang: str):
    processed_q = user_text if user_lang == "en" else translate(user_text, "en")

    rule_answer = check_rules(processed_q)
    if rule_answer:
        final_answer = rule_answer if user_lang == "en" else translate(rule_answer, user_lang)
        chat_history.append((user_text, final_answer))
        return final_answer, "rule"

    if rag_chain:
        result = rag_chain({"question": processed_q, "chat_history": chat_history})
        final_answer = result["answer"] if user_lang == "en" else translate(result["answer"], user_lang)
        chat_history.append((user_text, final_answer))
        return final_answer, "rag+llm"

    return "Error: RAG chain not initialized", "error"

# ---------------- Text endpoint ----------------
@app.post("/chat")
async def chat(query: Query):
    try:
        detected_lang = safe_detect(query.question)
        answer, source = process_text_query(query.question, detected_lang)
        return {"answer": answer, "source": source, "detected_language": detected_lang}
    except Exception as e:
        traceback.print_exc()
        return {"answer": "Internal Server Error", "error": str(e)}

# ---------------- Reset endpoint ----------------
@app.post("/reset")
async def reset():
    global chat_history
    chat_history = []
    return {"status": "chat history cleared"}
