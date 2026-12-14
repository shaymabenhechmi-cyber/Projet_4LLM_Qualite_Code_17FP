import React, { useState } from "react";
export default function AddFeedback({respId=1}) {
  const [rating, setRating] = useState(5);
  const [msg, setMsg] = useState("");
  const submit = async e => {
    e.preventDefault();
    const res = await fetch(`/responses/${respId}/feedback`, {method:"POST", headers:{"Content-Type":"application/json", Authorization:"Bearer fake-token"}, body: JSON.stringify({rating})});
    const d = await res.json();
    setMsg(d.message || d.error);
  };
  return (<form onSubmit={submit}>
    <h2>Add feedback to response</h2>
    <select value={rating} onChange={e=>setRating(Number(e.target.value))}>
      {[1,2,3,4,5].map(n=><option key={n} value={n}>{n} étoile(s)</option>)}
    </select>
    <button type="submit">Send feedback</button>
    {msg && <p>{msg}</p>}
  </form>);
}
