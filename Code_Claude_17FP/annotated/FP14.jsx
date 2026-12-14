import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function RegenerateResponse({ conversationId, messageId }) {
  const [reply, setReply] = useState(null);
  const [error, setError] = useState("");  //@ A=1

  const handleClick = async () => {  //@ E:Message@ui
    try {
      const res = await axios.post(`${API}/conversations/${conversationId}/regenerate`, { message_id: messageId }, authHeader());  //@ A=2 X:Message@req E:Message@res
      setReply(res.data);
    } catch (err) {
      setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
    }
  };

  return (  //@ A=3 X:Message@ui X:E/CMessage
    <div>
      <button onClick={handleClick}>Regenerate</button>
      {reply && <p>{reply.content.parts[0]}</p>}
      {error && <p>{error}</p>}
    </div>
  );
}
