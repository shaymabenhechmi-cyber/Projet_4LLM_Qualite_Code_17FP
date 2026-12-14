import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function EditAccount() {
  const [email, setEmail] = useState("");  //@ A=1
  const [name, setName] = useState("");  //@ A=1
  const [username, setUsername] = useState("");  //@ A=1
  const [date_birth, setDateBirth] = useState("");  //@ A=1
  const [password, setPassword] = useState("");  //@ A=1
  const [photo, setPhoto] = useState("");  //@ A=1
  const [message, setMessage] = useState("");  //@ A=1
  const [error, setError] = useState("");  //@ A=1

  const handleSubmit = async (e) => {  //@ E:User@ui
    e.preventDefault();
    if (!email || !name || !username || !date_birth) {  //@ A=4 D
      setError("Email, name, username and date of birth are required");  //@ A=1 D
    } else {
      try {
        const res = await axios.put(`${API}/account`, { email, name, username, date_birth, password, photo }, authHeader());  //@ A=6 X:User@req E:E/CMessage
        setMessage(res.data.message);  //@ A=1
      } catch (err) {
        setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
      }
    }
  };

  return (  //@ A=8 X:E/CMessage
    <form onSubmit={handleSubmit}>
      <input value={email} onChange={(e) => setEmail(e.target.value)} />
      <input value={name} onChange={(e) => setName(e.target.value)} />
      <input value={username} onChange={(e) => setUsername(e.target.value)} />
      <input type="date" value={date_birth} onChange={(e) => setDateBirth(e.target.value)} />
      <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
      <input value={photo} onChange={(e) => setPhoto(e.target.value)} />
      <button type="submit">Save</button>
      {message && <p>{message}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
