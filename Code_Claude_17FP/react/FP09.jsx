import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function CreateConversation() {
  const [title, setTitle] = useState("");
  const [conversation, setConversation] = useState(null);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!title) {
      setError("Title is required");
    } else {
      try {
        const res = await axios.post(`${API}/conversations`, { title }, authHeader());
        setConversation(res.data.conversation);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");
      }
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input value={title} onChange={(e) => setTitle(e.target.value)} />
      <button type="submit">Create</button>
      {conversation && <p>{conversation.title}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
