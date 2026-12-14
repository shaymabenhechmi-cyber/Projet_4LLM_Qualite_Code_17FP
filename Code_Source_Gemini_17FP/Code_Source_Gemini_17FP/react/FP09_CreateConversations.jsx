import React, { useState } from "react";
import axios from "axios";

export default function CreateConversations() {
  const [formData, setFormData] = useState({});
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const res = await axios.post("/api/req2/create_conversations", formData);
      setMessage(res.data.message || "Create conversations successful");
    } catch (err) {
      setError(err.response?.data?.error || "Unexpected Error");
    }
  };

  return (
    <div className="fp-card" data-fp="FP09">
      <h3>FP09: Create conversations</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="id, user_id, title, created_at, updated_at, mapping"
          onChange={(e) => setFormData({ ...formData, value: e.target.value })}
        />
        <button type="submit">Submit</button>
      </form>
      {message && <p className="msg-success">{message}</p>}
      {error && <p className="msg-error">{error}</p>}
    </div>
  );
}
