import React, { useState } from "react";
export default function DeleteConversation({convId=1}) {
  const [msg, setMsg] = useState("");
  const submit = async () => {
    const res = await fetch(`/conversations/${convId}`, {method:"DELETE", headers:{Authorization:"Bearer fake-token"}});
    const d = await res.json();
    setMsg(d.message || d.error);
  };
  return (<div>
    <h2>Delete Conversation</h2>
    <button onClick={submit}>Delete</button>
    {msg && <p>{msg}</p>}
  </div>);
}
