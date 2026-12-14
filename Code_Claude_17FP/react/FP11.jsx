import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function DeleteConversation({ conversationId }) {
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleClick = async () => {
    try {
      const res = await axios.delete(`${API}/conversations/${conversationId}`, authHeader());
      setMessage(res.data.message);
    } catch (err) {
      setError(err.response?.data?.error || "Network error");
    }
  };

  return (
    <div>
      <button onClick={handleClick}>Delete</button>
      {message && <p>{message}</p>}
      {error && <p>{error}</p>}
    </div>
  );
}
