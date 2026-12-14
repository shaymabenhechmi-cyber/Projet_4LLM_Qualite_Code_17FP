import React, { useState } from "react";
import axios from "axios";

export default function ViewConversationsHistory() {
  const [formData, setFormData] = useState({});
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const res = await axios.post("/api/req2/view_conversations_history", formData);
      setMessage(res.data.message || "View conversations history successful");
    } catch (err) {
      setError(err.response?.data?.error || "Unexpected Error");
    }
  };

  return (
    <div className="fp-card" data-fp="FP08">
      <h3>FP08: View conversations history</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="id, user_id, title, created_at, updated_at"
          onChange={(e) => setFormData({ ...formData, value: e.target.value })}
        />
        <button type="submit">Submit</button>
      </form>
      {message && <p className="msg-success">{message}</p>}
      {error && <p className="msg-error">{error}</p>}
    </div>
  );
}
