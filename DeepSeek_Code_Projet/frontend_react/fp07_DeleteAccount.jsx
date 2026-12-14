import React, { useState } from "react";
export default function DeleteAccount({userId="user1"}) {
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState("");
  const submit = async e => {
    e.preventDefault();
    const res = await fetch(`/account/${userId}`, {method:"DELETE", headers:{"Content-Type":"application/json", Authorization:"Bearer fake-token"}, body: JSON.stringify({password})});
    const d = await res.json();
    setMsg(d.message || d.error);
  };
  return (<form onSubmit={submit}>
    <h2>Delete account</h2>
    <input type="password" placeholder="Password" value={password} onChange={e=>setPassword(e.target.value)}/>
    <button type="submit">Delete</button>
    {msg && <p>{msg}</p>}
  </form>);
}
