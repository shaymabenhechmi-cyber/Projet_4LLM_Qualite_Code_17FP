import { useState } from "react";
import axios from "axios";
import { getProviderToken } from "./providers";

const API = "http://127.0.0.1:5000";

export default function RegisterExternal() {
  const [date_birth, setDateBirth] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!date_birth) {
      setError("Date of birth is required");
    } else {
      try {
        const credential = await getProviderToken("google");
        const res = await axios.post(`${API}/register/external`, { token: credential, date_birth });
        setMessage(res.data.message);
      } catch (err) {
        setError(err.response?.data?.error || "Network error");
      }
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input type="date" value={date_birth} onChange={(e) => setDateBirth(e.target.value)} />
      <button type="submit">Register with Google</button>
      {message && <p>{message}</p>}
      {error && <p>{error}</p>}
    </form>
  );
}
