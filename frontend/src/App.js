import { useState } from "react";

function App() {
  const [message, setMessage] = useState("");
  const [response, setResponse] = useState("");

  const sendMessage = async () => {
    setResponse("Loading...");

    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message }),
      });

      const data = await res.json();
      setResponse(data.response);
    } catch (err) {
      setResponse("Backend not reachable");
    }
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h2>SanchAI Weather Assistant 🌦️</h2>

      <input
        type="text"
        placeholder="Ask about weather..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        style={{ width: "320px", padding: "8px" }}
      />

      <br /><br />

      <button onClick={sendMessage} style={{ padding: "8px 16px" }}>
        Send
      </button>

      <br /><br />

      <strong>Response:</strong>
      <p>{response}</p>
    </div>
  );
}

export default App;
