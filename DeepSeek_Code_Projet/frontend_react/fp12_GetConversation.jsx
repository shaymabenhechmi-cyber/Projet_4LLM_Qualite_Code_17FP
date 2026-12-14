import React, { useEffect, useState } from "react";
export default function GetConversation({convId=1}) {
  const [conv, setConv] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    fetch(`/conversations/${convId}`, {headers:{Authorization:"Bearer fake-token"}})
      .then(r=>r.json()).then(d=>{ if(d.error) setError(d.error); else setConv(d.conversation); });
  }, [convId]);
  return (<div>
    <h2>Get conversation</h2>
    {error && <p>{error}</p>}
    {conv && <div><h3>{conv.title}</h3><ul>{conv.messages.map((m,i)=><li key={i}>{m}</li>)}</ul></div>}
  </div>);
}
