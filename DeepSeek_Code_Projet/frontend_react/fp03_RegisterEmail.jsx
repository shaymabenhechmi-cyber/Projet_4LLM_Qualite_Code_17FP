import React, { useState } from "react";
export default function RegisterEmail() {
  const [form, setForm] = useState({email:"",password:"",confirm_password:"",name:"",username:"",date_birth:"",photo:""});
  const [msg, setMsg] = useState("");
  const change = e => setForm({...form, [e.target.name]: e.target.value});
  const submit = async (e) => {
    e.preventDefault();
    const res = await fetch("/register/email", {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify(form)});
    const d = await res.json();
    setMsg(d.message || d.error);
  };
  return (<form onSubmit={submit}>
    <h2>Register with email</h2>
    <input name="email" placeholder="Email" onChange={change}/>
    <input name="password" type="password" placeholder="Password" onChange={change}/>
    <input name="confirm_password" type="password" placeholder="Confirm" onChange={change}/>
    <input name="name" placeholder="Name" onChange={change}/>
    <input name="username" placeholder="Username" onChange={change}/>
    <input name="date_birth" type="date" onChange={change}/>
    <input name="photo" placeholder="Photo URL" onChange={change}/>
    <button type="submit">Register</button>
    {msg && <p>{msg}</p>}
  </form>);
}
