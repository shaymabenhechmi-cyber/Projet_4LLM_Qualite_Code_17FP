import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function CreateConversation() {
  const [title, setTitle] = useState("");  //@ A=1
  const [conversation, setConversation] = useState(null);
  const [error, setError] = useState("");  //@ A=1

  const handleSubmit = async (e) => {  //@ E:Conversation@ui
    e.preventDefault();
    if (!title) {  //@ A=1 D
      setError("Title is required");  //@ A=1 D
    } else {
      try {
        const res = await axios.post(`${API}/conversations`, { title }, authHeader());  //@ A=1 X:Conversation@req E:Conversation@res
        setConversation(res.data.conversation);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
      }
    }
  };

  return (  //@ A=3 X:Conversation@ui X:E/CMessage
    <form onSubmit={handleSubmit}>
      <input value={title} onChange={(e) => setTitle(e.target.value)} />
      <button type="submit">Create</button>
      {conversation && <p>{conversation.title}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
