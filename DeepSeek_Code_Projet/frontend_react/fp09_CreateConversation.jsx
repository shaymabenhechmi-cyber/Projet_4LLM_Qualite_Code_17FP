import React, { useState } from "react";
export default function CreateConversation() {
  const [title, setTitle] = useState("");
  const [msg, setMsg] = useState("");
  const submit = async e => {
    e.preventDefault();
    const res = await fetch("/conversations", {method:"POST", headers:{"Content-Type":"application/json", Authorization:"Bearer fake-token"}, body: JSON.stringify({title})});
    const d = await res.json();
    setMsg(d.message || d.error);
  };
  return (<form onSubmit={submit}>
    <h2>Create conversations</h2>
    <input placeholder="Title" value={title} onChange={e=>setTitle(e.target.value)}/>
    <button type="submit">Create</button>
    {msg && <p>{msg}</p>}
  </form>);
}
