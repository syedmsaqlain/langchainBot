import React, { useState, useEffect, useRef } from "react";

export default function App() {
  const [question, setQuestion] = useState("");
  const [chat, setChat] = useState([]);
  const [listening, setListening] = useState(false);
  const [lang, setLang] = useState("en-US");

  const recognitionRef = useRef(null);

  // Initialize SpeechRecognition
  useEffect(() => {
    const SpeechRecognition =
      window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) return;

    recognitionRef.current = new SpeechRecognition();
    recognitionRef.current.continuous = false;
    recognitionRef.current.interimResults = false;

    recognitionRef.current.onresult = async (event) => {
      const transcript = event.results[0][0].transcript;
      await sendQuery(transcript);
    };

    recognitionRef.current.onend = () => setListening(false);
  }, []);

  const sendQuery = async (text) => {
    if (!text) return;
    setChat((prev) => [...prev, { text: "User: " + text, type: "user" }]);
    setQuestion("");

    try {
      const res = await fetch("http://localhost:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: text }),
      });
      const data = await res.json();
      setChat((prev) => [...prev, { text: "Response: " + data.answer, type: "response" }]);
    } catch (err) {
      setChat((prev) => [...prev, { text: "Response: [Error connecting to server]", type: "response" }]);
    }
  };

  const handleTextSubmit = () => sendQuery(question);

  const handleKeyPress = (e) => {
    if (e.key === "Enter") handleTextSubmit();
  };

  const startListening = () => {
    if (!recognitionRef.current) return;
    recognitionRef.current.lang = lang;
    recognitionRef.current.start();
    setListening(true);
  };

  return (
    <div style={{
      fontFamily: "Arial, sans-serif",
      background: "#f9f9f9",
      height: "100vh",
      display: "flex",
      flexDirection: "column",
      alignItems: "center",
      margin: 0,
      padding: 0
    }}>
      <header style={{
        background: "#2c3e50",
        color: "white",
        padding: 20,
        width: "100%",
        textAlign: "center",
        boxShadow: "0 2px 6px rgba(0,0,0,0.2)"
      }}>
        <h1>LangChain Support Bot</h1>
        <p>Powered by Static Rules + RAG Model + LLM (Gemini)</p>
      </header>

      <div style={{
        marginTop: 10,
        width: "80%",
        maxWidth: 800,
        background: "white",
        borderRadius: 10,
        boxShadow: "0 2px 10px rgba(0,0,0,0.1)",
        display: "flex",
        flexDirection: "column",
        flexGrow: 1,
        overflow: "hidden"
      }}>
        <div style={{
          flexGrow: 1,
          padding: 15,
          overflowY: "auto",
          background: "#f4f6f8"
        }}>
          {chat.map((msg, idx) => (
            <div
              key={idx}
              style={{
                margin: "10px 0",
                padding: "10px 15px",
                borderRadius: 15,
                maxWidth: "75%",
                lineHeight: 1.4,
                wordWrap: "break-word",
                background: msg.type === "user" ? "#3498db" : "#2ecc71",
                color: "white",
                alignSelf: msg.type === "user" ? "flex-start" : "flex-end"
              }}
            >
              {msg.text}
            </div>
          ))}
        </div>

        <div style={{
          display: "flex",
          padding: 10,
          background: "#ecf0f1",
          borderTop: "1px solid #ddd",
          flexShrink: 0,
          alignItems: "center",
          gap: 10
        }}>
          <input
            type="text"
            placeholder="Type your message here..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyPress={handleKeyPress}
            style={{ flex: 1, padding: 10, borderRadius: 5, border: "1px solid #ccc", fontSize: 14 }}
          />
          <button onClick={handleTextSubmit}>Ask</button>
          <button onClick={startListening}>{listening ? "Listening..." : "🎤 Speak"}</button>
          <select value={lang} onChange={(e) => setLang(e.target.value)} style={{ padding: 8, fontSize: 14, borderRadius: 5 }}>
            <option value="en-US">English</option>
            <option value="ur-PK">Urdu</option>
            <option value="es-ES">Spanish</option>
          </select>
        </div>
      </div>
    </div>
  );
}
