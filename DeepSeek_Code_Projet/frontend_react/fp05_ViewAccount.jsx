import React, { useEffect, useState } from "react";
export default function ViewAccount({userId="user1"}) {
  const [account, setAccount] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    fetch(`/account/${userId}`, {headers:{Authorization:"Bearer fake-token"}})
      .then(r=>r.json()).then(d=>{ if(d.error) setError(d.error); else setAccount(d.account); });
  }, [userId]);
  return (<div>
    <h2>View account details</h2>
    {error && <p>{error}</p>}
    {account && <ul><li>Name: {account.name}</li><li>Email: {account.email}</li></ul>}
  </div>);
}
