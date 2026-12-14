import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [user, setUser] = useState(null);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!email || !password) {
      setError("Email and password are required");
    } else {
      try {
        const res = await axios.post(`${API}/login`, { email, password });
        localStorage.setItem("token", res.data.token);
        setUser(res.data.user);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");
      }
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input value={email} onChange={(e) => setEmail(e.target.value)} />
      <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
      <button type="submit">Login</button>
      {user && <p>Welcome {user.name}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
