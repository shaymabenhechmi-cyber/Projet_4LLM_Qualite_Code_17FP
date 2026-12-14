import React, { useState } from "react";
export default function RegenerateResponse({respId=1}) {
  const [prompt, setPrompt] = useState("");
  const [answer, setAnswer] = useState("");
  const [msg, setMsg] = useState("");
  const submit = async e => {
    e.preventDefault();
    const res = await fetch(`/responses/${respId}/regenerate`, {method:"POST", headers:{"Content-Type":"application/json", Authorization:"Bearer fake-token"}, body: JSON.stringify({prompt})});
    const d = await res.json();
    setMsg(d.message || d.error);
    if (d.response) setAnswer(d.response.answer);
  };
  return (<form onSubmit={submit}>
    <h2>Regenerate response</h2>
    <textarea placeholder="Same prompt" value={prompt} onChange={e=>setPrompt(e.target.value)}/>
    <button type="submit">Regenerate</button>
    {msg && <p>{msg}</p>}
    {answer && <p><strong>Answer:</strong> {answer}</p>}
  </form>);
}
