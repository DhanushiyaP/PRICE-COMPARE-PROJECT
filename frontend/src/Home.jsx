import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

function Home() {
  const [products, setProducts] = useState([]);
  const [search, setSearch] = useState("");

  const token = localStorage.getItem("token");
  const username = localStorage.getItem("username");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/products/")
      .then((res) => res.json())
      .then((data) => setProducts(data))
      .catch((err) => console.error(err));
  }, []);

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("username");
    window.location.reload();
  };

  const handleVote = (productId, isLike) => {
    if (!token) return alert("Login first!");

    const comment = prompt("Enter your tip:");
    if (comment === null) return;

    fetch("http://127.0.0.1:8000/api/add-review/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        username,
        product_id: productId,
        comment,
        is_like: isLike,
      }),
    })
      .then((res) => res.json())
      .then((data) => {
        setProducts((prev) =>
          prev.map((p) =>
            p.id === productId
              ? {
                  ...p,
                  total_likes: data.likes,
                  total_dislikes: data.dislikes,
                  trust_percentage:
                    data.likes + data.dislikes > 0
                      ? Math.floor(
                          (data.likes / (data.likes + data.dislikes)) * 100
                        )
                      : 0,
                  reviews: data.reviews,
                }
              : p
          )
        );
      });
  };

  const filteredProducts = products.filter((p) =>
    p.name?.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div style={{ background: "#eef2f7", minHeight: "100vh" }}>
      {/* NAVBAR */}
      <div
        style={{
          background: "linear-gradient(90deg,#4f46e5,#7c3aed)",
          padding: "18px 30px",
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          color: "white",
          boxShadow: "0 4px 15px rgba(0,0,0,0.15)",
        }}
      >
        <h2 style={{ fontWeight: "bold" }}>🛒 TrustCart</h2>

        <input
          placeholder="Search products..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          style={{
            padding: "10px 15px",
            width: "280px",
            borderRadius: "25px",
            border: "none",
            outline: "none",
          }}
        />

        <div>
          {token ? (
            <>
              <span style={{ marginRight: "15px" }}>👤 {username}</span>
              <button
                onClick={handleLogout}
                style={{
                  background: "#ef4444",
                  color: "white",
                  border: "none",
                  padding: "8px 15px",
                  borderRadius: "8px",
                  cursor: "pointer",
                }}
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link
                to="/login"
                style={{ color: "white", marginRight: "10px" }}
              >
                Login
              </Link>
              <Link to="/signup" style={{ color: "white" }}>
                Signup
              </Link>
            </>
          )}
        </div>
      </div>

      {/* PRODUCTS */}
      <div
        style={{
          padding: "30px",
          display: "grid",
          gridTemplateColumns: "repeat(auto-fill,minmax(300px,1fr))",
          gap: "25px",
        }}
      >
        {filteredProducts.length === 0 ? (
          <p>No products found 😢</p>
        ) : (
          filteredProducts.map((product) => {
            const sorted = [...(product.prices || [])].sort(
              (a, b) => a.price - b.price
            );

            const cheapest = sorted[0]?.price;

            return (
              <div
                key={product.id}
                style={{
                  background: "white",
                  borderRadius: "18px",
                  padding: "20px",
                  boxShadow: "0 8px 25px rgba(0,0,0,0.08)",
                  transition: "0.3s",
                }}
              >
                <img
                  src={product.image}
                  alt={product.name}
                  style={{
                    width: "100%",
                    height: "220px",
                    objectFit: "contain",
                    marginBottom: "15px",
                  }}
                />

                <h3 style={{ marginBottom: "5px" }}>{product.name}</h3>
                <p style={{ color: "#666" }}>{product.brand}</p>

                <div
                  style={{
                    background: "#ecfdf5",
                    color: "#059669",
                    padding: "8px",
                    borderRadius: "8px",
                    margin: "10px 0",
                    fontWeight: "bold",
                  }}
                >
                  Trust Score: {product.trust_percentage || 0}% ⭐
                </div>

                {/* REVIEWS */}
                <div
                  style={{
                    background: "#f9fafb",
                    padding: "10px",
                    borderRadius: "10px",
                    marginBottom: "12px",
                    maxHeight: "120px",
                    overflowY: "auto",
                  }}
                >
                  <h4>💬 Tips</h4>
                  {product.reviews?.length ? (
                    product.reviews.map((r, i) => (
                      <p key={i} style={{ fontSize: "14px" }}>
                        <b>{r.username}</b>: {r.comment}{" "}
                        {r.is_like ? "👍" : "👎"}
                      </p>
                    ))
                  ) : (
                    <p>No tips yet</p>
                  )}
                </div>

                {/* VOTE BUTTONS */}
                <div
                  style={{
                    display: "flex",
                    gap: "10px",
                    marginBottom: "15px",
                  }}
                >
                  <button
                    onClick={() => handleVote(product.id, true)}
                    style={{
                      flex: 1,
                      background: "#22c55e",
                      color: "white",
                      border: "none",
                      padding: "10px",
                      borderRadius: "8px",
                    }}
                  >
                    👍 Like
                  </button>

                  <button
                    onClick={() => handleVote(product.id, false)}
                    style={{
                      flex: 1,
                      background: "#ef4444",
                      color: "white",
                      border: "none",
                      padding: "10px",
                      borderRadius: "8px",
                    }}
                  >
                    👎 Dislike
                  </button>
                </div>

                {/* PRICES */}
                {sorted.map((p, i) => (
                  <div
                    key={i}
                    style={{
                      background:
                        p.price === cheapest ? "#dcfce7" : "#f3f4f6",
                      padding: "10px",
                      borderRadius: "10px",
                      marginBottom: "10px",
                    }}
                  >
                    <b>₹{p.price}</b> - {p.store.name}
                    {p.price === cheapest && " ⭐ Best Deal"}

                    <a
                      href={p.product_link}
                      target="_blank"
                      rel="noreferrer"
                    >
                      <button
                        style={{
                          width: "100%",
                          marginTop: "8px",
                          background:
                            p.price === cheapest ? "#16a34a" : "#6b7280",
                          color: "white",
                          border: "none",
                          padding: "8px",
                          borderRadius: "8px",
                        }}
                      >
                        {p.price === cheapest
                          ? "Buy Best Deal"
                          : "View Product"}
                      </button>
                    </a>
                  </div>
                ))}
              </div>
            );
          })
        )}
      </div>
    </div>
  );
}

export default Home;