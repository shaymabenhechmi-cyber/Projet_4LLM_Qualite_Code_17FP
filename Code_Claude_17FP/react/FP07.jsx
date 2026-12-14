import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function DeleteAccount() {
  const [password, setPassword] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!password) {
      setError("Password is required");
    } else {
      try {
        const res = await axios.delete(`${API}/account`, { data: { password }, ...authHeader() });
        setMessage(res.data.message);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");
      }
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
      <button type="submit">Delete my account</button>
      {message && <p>{message}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
