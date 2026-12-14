import React from "react";
export default function RegisterExternal() {
  const register = (provider) => {
    fetch("/register/external", {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({provider_token:"google_123", email:"ext@mail.com", name:"Ext", date_birth:"2000-01-01", photo:"url"})})
      .then(r=>r.json()).then(d=>alert(d.message || d.error));
  };
  return (<div>
    <h2>Register with external app</h2>
    <button onClick={()=>register("google")}>Register with Google</button>
  </div>);
}
