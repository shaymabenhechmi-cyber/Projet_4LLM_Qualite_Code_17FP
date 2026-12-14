import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function GenerateResponse({ conversationId }) {
  const [content, setContent] = useState("");
  const [reply, setReply] = useState(null);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!content) {
      setError("Prompt is required");
    } else {
      try {
        const res = await axios.post(`${API}/conversations/${conversationId}/generate`, { content }, authHeader());
        setReply(res.data);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");
      }
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input value={content} onChange={(e) => setContent(e.target.value)} />
      <button type="submit">Send</button>
      {reply && <p>{reply.content.parts[0]}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
