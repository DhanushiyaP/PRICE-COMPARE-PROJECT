import { useEffect, useState } from "react";
import API from "../api";

function ProductList() {

  const [products, setProducts] = useState([]);
  const [search, setSearch] = useState("");

  useEffect(() => {

    API.get("products/")
      .then(res => setProducts(res.data))
      .catch(err => console.log(err));

  }, []);

  // Filter products based on search
  const filteredProducts = products.filter(product =>
    product.name.toLowerCase().includes(search.toLowerCase())
  );

  return (

    <div>

      {/* Search Bar */}
      <input
        type="text"
        placeholder="Search products..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
      />

      <div className="product-container">

        {filteredProducts.map(product => (

          <div className="product-card" key={product.id}>

            <img src={product.image} width="150" alt={product.name} />

            <h3>{product.name}</h3>
            <p>{product.brand}</p>
            <p>{product.description}</p>

          </div>

        ))}

      </div>

    </div>

  );
}

export default ProductList;