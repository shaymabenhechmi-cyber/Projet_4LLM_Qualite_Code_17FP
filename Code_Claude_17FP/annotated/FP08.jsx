import { useEffect, useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function ConversationHistory() {
  const [history, setHistory] = useState([]);
  const [error, setError] = useState("");  //@ A=1

  useEffect(() => {  //@ E:Conversation@ui
    const load = async () => {
      try {
        const res = await axios.get(`${API}/conversations`, authHeader());  //@ A=0 X:Conversation@req E:Conversation@res
        setHistory(res.data.conversations);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
      }
    };
    load();
  }, []);

  return (  //@ A=4 X:Conversation@ui X:E/CMessage
    <div>
      {history.map((c) => (
      <li key={c.id}>{c.title} - {c.updated_at}</li>
      ))}
      {error && <p>{error}</p>}
    </div>
  );
}
