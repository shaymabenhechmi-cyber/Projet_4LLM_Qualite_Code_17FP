import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function ShareConversation({ conversationId }) {
  const [shared, setShared] = useState(null);
  const [error, setError] = useState("");

  const handleClick = async () => {
    try {
      const res = await axios.post(`${API}/conversations/${conversationId}/share`, {}, authHeader());
      setShared(res.data);
    } catch (err) {
      setError(err.response?.data?.error || "Network error");
    }
  };

  return (
    <div>
      <button onClick={handleClick}>Share</button>
      {shared && <p>{shared.link} ({shared.acronym})</p>}
      {error && <p>{error}</p>}
    </div>
  );
}
