import React, { useState } from "react";
import axios from "axios";

export default function DeleteConversation() {
  const [formData, setFormData] = useState({});
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const res = await axios.post("/api/req2/delete_conversation", formData);
      setMessage(res.data.message || "Delete Conversation successful");
    } catch (err) {
      setError(err.response?.data?.error || "Unexpected Error");
    }
  };

  return (
    <div className="fp-card" data-fp="FP11">
      <h3>FP11: Delete Conversation</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="id, user_id"
          onChange={(e) => setFormData({ ...formData, value: e.target.value })}
        />
        <button type="submit">Submit</button>
      </form>
      {message && <p className="msg-success">{message}</p>}
      {error && <p className="msg-error">{error}</p>}
    </div>
  );
}
