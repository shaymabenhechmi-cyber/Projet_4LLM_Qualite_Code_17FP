import React, { useState } from "react";
export default function ShareConversation({convId=1}) {
  const [token, setToken] = useState("");
  const [msg, setMsg] = useState("");
  const submit = async () => {
    const res = await fetch(`/conversations/${convId}/share`, {method:"POST", headers:{Authorization:"Bearer fake-token"}});
    const d = await res.json();
    setMsg(d.message || d.error);
    if (d.share_token) setToken(d.share_token);
  };
  return (<div>
    <h2>Share conversation</h2>
    <button onClick={submit}>Share</button>
    {msg && <p>{msg}</p>}
    {token && <p>Link: /shared/{token}</p>}
  </div>);
}
