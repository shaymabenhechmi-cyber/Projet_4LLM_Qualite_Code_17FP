import React, { useState } from "react";
export default function EditAccount({userId="user1"}) {
  const [form, setForm] = useState({name:"", email:""});
  const [msg, setMsg] = useState("");
  const change = e => setForm({...form, [e.target.name]: e.target.value});
  const submit = async e => {
    e.preventDefault();
    const res = await fetch(`/account/${userId}`, {method:"PUT", headers:{"Content-Type":"application/json", Authorization:"Bearer fake-token"}, body: JSON.stringify(form)});
    const d = await res.json();
    setMsg(d.message || d.error);
  };
  return (<form onSubmit={submit}>
    <h2>Edit account</h2>
    <input name="name" placeholder="Name" onChange={change}/>
    <input name="email" placeholder="Email" onChange={change}/>
    <button type="submit">Save</button>
    {msg && <p>{msg}</p>}
  </form>);
}
