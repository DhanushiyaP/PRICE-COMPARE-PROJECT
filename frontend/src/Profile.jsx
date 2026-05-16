import { useEffect } from "react";

function Profile() {
  const token = localStorage.getItem("token");
  const username = localStorage.getItem("username");

  useEffect(() => {
    if (!token) {
      alert("❌ Please login first");
      window.location.href = "/login";
    }
  }, [token]);

  return (
    <div style={{ textAlign: "center", marginTop: "100px" }}>
      <h2>👤 Profile</h2>

      {token && (
        <>
          <p>Welcome, <b>{username}</b> 🎉</p>
          <p>You are logged in ✅</p>
        </>
      )}
    </div>
  );
}

export default Profile;