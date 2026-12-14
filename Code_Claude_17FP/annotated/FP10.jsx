import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function RenameConversation({ conversationId }) {
  const [title, setTitle] = useState("");  //@ A=1
  const [message, setMessage] = useState("");  //@ A=1
  const [error, setError] = useState("");  //@ A=1

  const handleSubmit = async (e) => {  //@ E:Conversation@ui
    e.preventDefault();
    if (!title) {  //@ A=1 D
      setError("Title is required");  //@ A=1 D
    } else {
      try {
        const res = await axios.put(`${API}/conversations/${conversationId}`, { title }, authHeader());  //@ A=2 X:Conversation@req E:E/CMessage
        setMessage(res.data.message);  //@ A=1
      } catch (err) {
        setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
      }
    }
  };

  return (  //@ A=3 X:E/CMessage
    <form onSubmit={handleSubmit}>
      <input value={title} onChange={(e) => setTitle(e.target.value)} />
      <button type="submit">Rename</button>
      {message && <p>{message}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
