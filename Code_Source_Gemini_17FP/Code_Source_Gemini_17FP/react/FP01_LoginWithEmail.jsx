import React, { useState } from "react";
import axios from "axios";

export default function LoginWithEmail() {
  const [formData, setFormData] = useState({});
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const res = await axios.post("/api/req1/login_with_email", formData);
      setMessage(res.data.message || "Login with email successful");
    } catch (err) {
      setError(err.response?.data?.error || "Unexpected Error");
    }
  };

  return (
    <div className="fp-card" data-fp="FP01">
      <h3>FP01: Login with email</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="id, email, password, name, username"
          onChange={(e) => setFormData({ ...formData, value: e.target.value })}
        />
        <button type="submit">Submit</button>
      </form>
      {message && <p className="msg-success">{message}</p>}
      {error && <p className="msg-error">{error}</p>}
    </div>
  );
}
