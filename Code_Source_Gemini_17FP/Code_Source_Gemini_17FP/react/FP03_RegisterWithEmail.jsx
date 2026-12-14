import React, { useState } from "react";
import axios from "axios";

export default function RegisterWithEmail() {
  const [formData, setFormData] = useState({});
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const res = await axios.post("/api/req1/register_with_email", formData);
      setMessage(res.data.message || "Register with email successful");
    } catch (err) {
      setError(err.response?.data?.error || "Unexpected Error");
    }
  };

  return (
    <div className="fp-card" data-fp="FP03">
      <h3>FP03: Register with email</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="id, name, username, email, password, date_birth, photo"
          onChange={(e) => setFormData({ ...formData, value: e.target.value })}
        />
        <button type="submit">Submit</button>
      </form>
      {message && <p className="msg-success">{message}</p>}
      {error && <p className="msg-error">{error}</p>}
    </div>
  );
}
