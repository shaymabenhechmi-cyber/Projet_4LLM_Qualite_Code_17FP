import { useEffect, useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function ConversationView({ conversationId }) {
  const [conversation, setConversation] = useState(null);
  const [error, setError] = useState("");  //@ A=1

  useEffect(() => {  //@ E:Conversation@ui
    const load = async () => {
      try {
        const res = await axios.get(`${API}/conversations/${conversationId}`, authHeader());  //@ A=1 X:Conversation@req E:Conversation@res
        setConversation(res.data);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
      }
    };
    load();
  }, [conversationId]);

  return (  //@ A=6 X:Conversation@ui X:E/CMessage
    <div>
      {conversation && (
      <div>
      <h2>{conversation.title}</h2>
      {conversation.mapping.messages.map((m) => (
      <p key={m.id}>{m.content.parts[0]}</p>
      ))}
      </div>
      )}
      {error && <p>{error}</p>}
    </div>
  );
}
