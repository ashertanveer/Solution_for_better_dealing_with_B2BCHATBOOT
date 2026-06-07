import { useState } from "react";
import axios from "axios";

export default function ChatPage() {
  const [clientName, setClientName] = useState("");
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [feedback, setFeedback] = useState("");

  const handleSubmit = async (event) => {
    event.preventDefault();
    if (!clientName || !question) {
      setFeedback("Please enter your name and a question.");
      return;
    }

    setFeedback("");
    setLoading(true);

    try {
      const response = await axios.post("http://localhost:8000/chat", {
        client_name: clientName,
        question,
      });

      setMessages((prev) => [
        ...prev,
        { role: "user", text: question },
        { role: "assistant", text: response.data.answer },
      ]);
      setQuestion("");
    } catch (error) {
      setFeedback("Unable to reach the chatbot. Please try again later.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="page-section">
      <h2>Client Chat</h2>
      <form onSubmit={handleSubmit} className="chat-form">
        <label>
          Client name
          <input
            value={clientName}
            onChange={(event) => setClientName(event.target.value)}
            placeholder="Enter your name"
          />
        </label>
        <label>
          Question
          <textarea
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="Ask about logistics, contracts, schedules, or FAQs"
          />
        </label>
        <button type="submit" disabled={loading}>
          {loading ? "Thinking..." : "Send"}
        </button>
        {feedback && <p className="feedback">{feedback}</p>}
      </form>

      <div className="chat-window">
        {messages.length === 0 ? (
          <p>Ask a question to receive an answer from uploaded SPSL documents.</p>
        ) : (
          messages.map((message, index) => (
            <div key={index} className={`chat-message ${message.role}`}>
              <strong>{message.role === "user" ? "You" : "SPSL Bot"}</strong>
              <p>{message.text}</p>
            </div>
          ))
        )}
      </div>
    </section>
  );
}
