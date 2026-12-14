import { useState } from "react";
import axios from "axios";
import { getProviderToken } from "./providers";

const API = "http://127.0.0.1:5000";

export default function LoginExternal() {
  const [user, setUser] = useState(null);
  const [error, setError] = useState("");

  const handleClick = async () => {
    try {
      const credential = await getProviderToken("google");
      const res = await axios.post(`${API}/login/external`, { token: credential });
      localStorage.setItem("token", res.data.token);
      setUser(res.data.user);
    } catch (err) {
      setError(err.response?.data?.error || "Network error");
    }
  };

  return (
    <div>
      <button onClick={handleClick}>Continue with Google</button>
      {user && <p>Welcome {user.name}</p>}
      {error && <p>{error}</p>}
    </div>
  );
}
