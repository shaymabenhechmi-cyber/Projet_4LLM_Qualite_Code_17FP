import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function MessageFeedbackButtons({ conversationId, messageId }) {
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleClick = async (rating) => {
    try {
      const res = await axios.post(`${API}/conversations/${conversationId}/messages/${messageId}/feedback`, { rating }, authHeader());
      setMessage(res.data.message);
    } catch (err) {
      setError(err.response?.data?.error || "Network error");
    }
  };

  return (
    <div>
      <button onClick={() => handleClick("like")}>Like</button>
      <button onClick={() => handleClick("dislike")}>Dislike</button>
      {message && <p>{message}</p>}
      {error && <p>{error}</p>}
    </div>
  );
}
