import React, { useState } from "react";
import axios from "axios";

export default function LoginWithExternalApp() {
  const [formData, setFormData] = useState({});
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const res = await axios.post("/api/req1/login_with_external_app", formData);
      setMessage(res.data.message || "Login with external app successful");
    } catch (err) {
      setError(err.response?.data?.error || "Unexpected Error");
    }
  };

  return (
    <div className="fp-card" data-fp="FP02">
      <h3>FP02: Login with external app</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="id, email, name, username, photo"
          onChange={(e) => setFormData({ ...formData, value: e.target.value })}
        />
        <button type="submit">Submit</button>
      </form>
      {message && <p className="msg-success">{message}</p>}
      {error && <p className="msg-error">{error}</p>}
    </div>
  );
}
