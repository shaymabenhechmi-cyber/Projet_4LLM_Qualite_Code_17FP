import React from "react";
export default function LoginExternal() {
  const login = (provider) => {
    fetch("/login/external", { method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({provider, token: "google_123"}) })
      .then(r=>r.json()).then(d=>alert(d.message || d.error));
  };
  return (<div>
    <h2>Login with external app</h2>
    <button onClick={()=>login("google")}>Login with Google</button>
    <button onClick={()=>login("facebook")}>Login with Facebook</button>
  </div>);
}
