import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function MessageFeedbackButtons({ conversationId, messageId }) {
  const [message, setMessage] = useState("");  //@ A=1
  const [error, setError] = useState("");  //@ A=1

  const handleClick = async (rating) => {  //@ A=1 E:MessageFeedback@ui
    try {
      const res = await axios.post(`${API}/conversations/${conversationId}/messages/${messageId}/feedback`, { rating }, authHeader());  //@ A=3 X:MessageFeedback@req E:E/CMessage
      setMessage(res.data.message);  //@ A=1
    } catch (err) {
      setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
    }
  };

  return (  //@ A=2 X:E/CMessage
    <div>
      <button onClick={() => handleClick("like")}>Like</button>
      <button onClick={() => handleClick("dislike")}>Dislike</button>
      {message && <p>{message}</p>}
      {error && <p>{error}</p>}
    </div>
  );
}
