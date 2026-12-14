import React, { useState } from "react";
import axios from "axios";

export default function GetConversation() {
  const [formData, setFormData] = useState({});
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const res = await axios.post("/api/req2/get_conversation", formData);
      setMessage(res.data.message || "Get conversation successful");
    } catch (err) {
      setError(err.response?.data?.error || "Unexpected Error");
    }
  };

  return (
    <div className="fp-card" data-fp="FP12">
      <h3>FP12: Get conversation</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="id, user_id, title, mapping, message"
          onChange={(e) => setFormData({ ...formData, value: e.target.value })}
        />
        <button type="submit">Submit</button>
      </form>
      {message && <p className="msg-success">{message}</p>}
      {error && <p className="msg-error">{error}</p>}
    </div>
  );
}
