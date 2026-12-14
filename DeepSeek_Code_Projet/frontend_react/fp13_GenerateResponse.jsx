import React, { useState } from "react";
export default function GenerateResponse() {
  const [prompt, setPrompt] = useState("");
  const [answer, setAnswer] = useState("");
  const [msg, setMsg] = useState("");
  const submit = async e => {
    e.preventDefault();
    const res = await fetch("/responses/generate", {method:"POST", headers:{"Content-Type":"application/json", Authorization:"Bearer fake-token"}, body: JSON.stringify({prompt})});
    const d = await res.json();
    setMsg(d.message || d.error);
    if (d.response) setAnswer(d.response.answer);
  };
  return (<form onSubmit={submit}>
    <h2>Generate response</h2>
    <textarea placeholder="Prompt" value={prompt} onChange={e=>setPrompt(e.target.value)}/>
    <button type="submit">Generate</button>
    {msg && <p>{msg}</p>}
    {answer && <p><strong>Answer:</strong> {answer}</p>}
  </form>);
}
