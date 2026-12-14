import React, { useEffect, useState } from "react";
export default function GetSharedConversation({token="abc123"}) {
  const [conv, setConv] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    fetch(`/shared/${token}`).then(r=>r.json()).then(d=>{
      if (d.error) setError(d.error); else setConv(d.conversation);
    });
  }, [token]);
  return (<div>
    <h2>Get shared conversation</h2>
    {error && <p>{error}</p>}
    {conv && <div><h3>{conv.title}</h3><ul>{conv.messages.map((m,i)=><li key={i}>{m}</li>)}</ul></div>}
  </div>);
}
