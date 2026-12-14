import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function DeleteAccount() {
  const [password, setPassword] = useState("");  //@ A=1
  const [message, setMessage] = useState("");  //@ A=1
  const [error, setError] = useState("");  //@ A=1

  const handleSubmit = async (e) => {  //@ E:User@ui
    e.preventDefault();
    if (!password) {  //@ A=1 D
      setError("Password is required");  //@ A=1 D
    } else {
      try {
        const res = await axios.delete(`${API}/account`, { data: { password }, ...authHeader() });  //@ A=1 X:User@req E:E/CMessage
        setMessage(res.data.message);  //@ A=1
      } catch (err) {
        setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
      }
    }
  };

  return (  //@ A=3 X:E/CMessage
    <form onSubmit={handleSubmit}>
      <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
      <button type="submit">Delete my account</button>
      {message && <p>{message}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
