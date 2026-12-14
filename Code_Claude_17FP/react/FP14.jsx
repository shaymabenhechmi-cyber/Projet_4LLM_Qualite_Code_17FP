import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function RegenerateResponse({ conversationId, messageId }) {
  const [reply, setReply] = useState(null);
  const [error, setError] = useState("");

  const handleClick = async () => {
    try {
      const res = await axios.post(`${API}/conversations/${conversationId}/regenerate`, { message_id: messageId }, authHeader());
      setReply(res.data);
    } catch (err) {
      setError(err.response?.data?.error || "Network error");
    }
  };

  return (
    <div>
      <button onClick={handleClick}>Regenerate</button>
      {reply && <p>{reply.content.parts[0]}</p>}
      {error && <p>{error}</p>}
    </div>
  );
}
