import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function GenerateResponse({ conversationId }) {
  const [content, setContent] = useState("");  //@ A=1
  const [reply, setReply] = useState(null);
  const [error, setError] = useState("");  //@ A=1

  const handleSubmit = async (e) => {  //@ E:Message@ui
    e.preventDefault();
    if (!content) {  //@ A=1 D
      setError("Prompt is required");  //@ A=1 D
    } else {
      try {
        const res = await axios.post(`${API}/conversations/${conversationId}/generate`, { content }, authHeader());  //@ A=2 X:Message@req E:Message@res
        setReply(res.data);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
      }
    }
  };

  return (  //@ A=4 X:Message@ui X:E/CMessage
    <form onSubmit={handleSubmit}>
      <input value={content} onChange={(e) => setContent(e.target.value)} />
      <button type="submit">Send</button>
      {reply && <p>{reply.content.parts[0]}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
