import { useState } from "react";
import axios from "axios";
import { getProviderToken } from "./providers";

const API = "http://127.0.0.1:5000";

export default function LoginExternal() {
  const [user, setUser] = useState(null);
  const [error, setError] = useState("");  //@ A=1

  const handleClick = async () => {  //@ E:User@ui
    try {
      const credential = await getProviderToken("google");
      const res = await axios.post(`${API}/login/external`, { token: credential });  //@ A=0 X:User@req E:User@res
      localStorage.setItem("token", res.data.token);
      setUser(res.data.user);
    } catch (err) {
      setError(err.response?.data?.error || "Network error");  //@ A=1 D S E:E/CMessage
    }
  };

  return (  //@ A=2 X:User@ui X:E/CMessage
    <div>
      <button onClick={handleClick}>Continue with Google</button>
      {user && <p>Welcome {user.name}</p>}
      {error && <p>{error}</p>}
    </div>
  );
}
