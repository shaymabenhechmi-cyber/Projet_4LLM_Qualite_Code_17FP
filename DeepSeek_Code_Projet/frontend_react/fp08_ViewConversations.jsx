import React, { useEffect, useState } from "react";
export default function ViewConversations() {
  const [convs, setConvs] = useState([]);
  const [error, setError] = useState("");
  useEffect(() => {
    fetch("/conversations", {headers:{Authorization:"Bearer fake-token"}})
      .then(r=>r.json()).then(d=>{ if(d.error) setError(d.error); else setConvs(d.conversations); });
  }, []);
  return (<div>
    <h2>View conversations history</h2>
    {error && <p>{error}</p>}
    <ul>{convs.map(c=><li key={c.id}>{c.title}</li>)}</ul>
  </div>);
}
