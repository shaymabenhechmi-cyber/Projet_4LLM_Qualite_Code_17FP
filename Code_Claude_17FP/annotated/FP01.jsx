import { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";

export default function Login() {
  const [email, setEmail] = useState("");  //@ A=1
  const [password, setPassword] = useState("");  //@ A=1
  const [user, setUser] = useState(null);
  const [error, setError] = useState("");  //@ A=1

  const handleSubmit = async (e) => {  //@ E:User@ui
    e.preventDefault();
    if (!email || !password) {  //@ A=2 D
      setError("Email and password are required");  //@ A=1 D
    } else {
      try {
        const res = await axios.post(`${API}/login`, { email, password });  //@ A=2 X:User@req E:User@res
        localStorage.setItem("token", res.data.token);
        setUser(res.data.user);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
      }
    }
  };

  return (  //@ A=4 X:User@ui X:E/CMessage
    <form onSubmit={handleSubmit}>
      <input value={email} onChange={(e) => setEmail(e.target.value)} />
      <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
      <button type="submit">Login</button>
      {user && <p>Welcome {user.name}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
