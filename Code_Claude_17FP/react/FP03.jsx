import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";

export default function Register() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [date_birth, setDateBirth] = useState("");
  const [name, setName] = useState("");
  const [username, setUsername] = useState("");
  const [photo, setPhoto] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!email || !password || !date_birth || !name || !username || !photo) {
      setError("All fields are required");
    } else {
      try {
        const res = await axios.post(`${API}/register`, { email, password, date_birth, name, username, photo });
        setMessage(res.data.message);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");
      }
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input value={email} onChange={(e) => setEmail(e.target.value)} />
      <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
      <input type="date" value={date_birth} onChange={(e) => setDateBirth(e.target.value)} />
      <input value={name} onChange={(e) => setName(e.target.value)} />
      <input value={username} onChange={(e) => setUsername(e.target.value)} />
      <input value={photo} onChange={(e) => setPhoto(e.target.value)} />
      <button type="submit">Register</button>
      {message && <p>{message}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
