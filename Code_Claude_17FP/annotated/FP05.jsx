import { useEffect, useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";
const authHeader = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } });

export default function AccountDetails() {
  const [user, setUser] = useState(null);
  const [error, setError] = useState("");  //@ A=1

  useEffect(() => {  //@ E:User@ui
    const load = async () => {
      try {
        const res = await axios.get(`${API}/account`, authHeader());  //@ A=0 X:User@req E:User@res
        setUser(res.data);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
      }
    };
    load();
  }, []);

  return (  //@ A=6 X:User@ui X:E/CMessage
    <div>
      {user && (
      <ul>
      <li>{user.name}</li>
      <li>{user.username}</li>
      <li>{user.email}</li>
      <li>{user.date_birth}</li>
      <li>{user.photo}</li>
      </ul>
      )}
      {error && <p>{error}</p>}
    </div>
  );
}
