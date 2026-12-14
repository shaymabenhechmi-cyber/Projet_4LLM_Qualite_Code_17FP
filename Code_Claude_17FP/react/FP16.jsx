import { useEffect, useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";

export default function SharedConversationView({ link }) {
  const [conversation, setConversation] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    const load = async () => {
      try {
        const res = await axios.get(`${API}/shared/${link}`);
        setConversation(res.data);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");
      }
    };
    load();
  }, [link]);

  return (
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
