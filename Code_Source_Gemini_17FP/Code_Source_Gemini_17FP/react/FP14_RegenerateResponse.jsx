import React, { useState } from "react";
import axios from "axios";

export default function RegenerateResponse() {
  const [formData, setFormData] = useState({});
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const res = await axios.post("/api/req2/regenerate_response", formData);
      setMessage(res.data.message || "Regenerate response successful");
    } catch (err) {
      setError(err.response?.data?.error || "Unexpected Error");
    }
  };

  return (
    <div className="fp-card" data-fp="FP14">
      <h3>FP14: Regenerate response</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="id, user_id, conversation_id, message_id, content, parts"
          onChange={(e) => setFormData({ ...formData, value: e.target.value })}
        />
        <button type="submit">Submit</button>
      </form>
      {message && <p className="msg-success">{message}</p>}
      {error && <p className="msg-error">{error}</p>}
    </div>
  );
}
