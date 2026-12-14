import React, { useState } from "react";
export default function LoginEmail() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState("");
  const submit = async (e) => {
    e.preventDefault();
    if (!email) return setMsg("Email missing");
    if (!password) return setMsg("Password missing");
    const res = await fetch("/login/email", { method: "POST", headers: {"Content-Type":"application/json"}, body: JSON.stringify({email, password}) });
    const data = await res.json();
    setMsg(data.message || data.error);
  };
  return (<form onSubmit={submit}>
    <h2>Login with email</h2>
    <input placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} />
    <input placeholder="Password" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
    <button type="submit">Login</button>
    {msg && <p>{msg}</p>}
  </form>);
}
