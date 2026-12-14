import { useState } from "react";
import axios from "axios";
import { getProviderToken } from "./providers";

const API = "http://127.0.0.1:5000";

export default function RegisterExternal() {
  const [date_birth, setDateBirth] = useState("");  //@ A=1
  const [message, setMessage] = useState("");  //@ A=1
  const [error, setError] = useState("");  //@ A=1

  const handleSubmit = async (e) => {  //@ E:User@ui
    e.preventDefault();
    if (!date_birth) {  //@ A=1 D
      setError("Date of birth is required");  //@ A=1 D
    } else {
      try {
        const credential = await getProviderToken("google");
        const res = await axios.post(`${API}/register/external`, { token: credential, date_birth });  //@ A=1 X:User@req E:E/CMessage
        setMessage(res.data.message);  //@ A=1
      } catch (err) {
        setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
      }
    }
  };

  return (  //@ A=3 X:E/CMessage
    <form onSubmit={handleSubmit}>
      <input type="date" value={date_birth} onChange={(e) => setDateBirth(e.target.value)} />
      <button type="submit">Register with Google</button>
      {message && <p>{message}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
