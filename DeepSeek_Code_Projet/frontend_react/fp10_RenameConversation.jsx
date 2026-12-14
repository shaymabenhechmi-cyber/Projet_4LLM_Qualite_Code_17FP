import React, { useState } from "react";
export default function RenameConversation({convId=1}) {
  const [title, setTitle] = useState("");
  const [msg, setMsg] = useState("");
  const submit = async e => {
    e.preventDefault();
    const res = await fetch(`/conversations/${convId}`, {method:"PATCH", headers:{"Content-Type":"application/json", Authorization:"Bearer fake-token"}, body: JSON.stringify({title})});
    const d = await res.json();
    setMsg(d.message || d.error);
  };
  return (<form onSubmit={submit}>
    <h2>Rename conversations</h2>
    <input placeholder="New title" value={title} onChange={e=>setTitle(e.target.value)}/>
    <button type="submit">Rename</button>
    {msg && <p>{msg}</p>}
  </form>);
}
