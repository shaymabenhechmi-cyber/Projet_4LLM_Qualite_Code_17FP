import React, { useState } from "react";
import axios from "axios";

export default function GetSharedConversation() {
  const [formData, setFormData] = useState({});
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const res = await axios.post("/api/req3/get_shared_conversation", formData);
      setMessage(res.data.message || "Get shared conversation successful");
    } catch (err) {
      setError(err.response?.data?.error || "Unexpected Error");
    }
  };

  return (
    <div className="fp-card" data-fp="FP16">
      <h3>FP16: Get shared conversation</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="link, acronym, title, mapping, message"
          onChange={(e) => setFormData({ ...formData, value: e.target.value })}
        />
        <button type="submit">Submit</button>
      </form>
      {message && <p className="msg-success">{message}</p>}
      {error && <p className="msg-error">{error}</p>}
    </div>
  );
}
