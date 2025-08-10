// Lista inicial de ejemplo
const initialProducts = [
  { id: 1, name: "Laptop", price: 1200 },
  { id: 2, name: "Teléfono", price: 800 },
];

function ProductCard({ product }) {
  return (
    <div className="card">
      <h3>{product.name}</h3>
      <p className="price">${product.price}</p>
    </div>
  );
}

function ProductList({ products }) {
  return (
    <div className="product-grid">
      {products.map((p) => (
        <ProductCard key={p.id} product={p} />
      ))}
    </div>
  );
}

function ProductForm({ onAdd }) {
  const [name, setName] = React.useState("");
  const [price, setPrice] = React.useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!name.trim() || !price) return;
    onAdd({ name: name.trim(), price: parseFloat(price) });
    setName("");
    setPrice("");
  };

  return (
    <form className="form" onSubmit={handleSubmit}>
      <div className="form-group">
        <label>Nombre</label>
        <input
          type="text"
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="Nuevo producto"
          required
        />
      </div>
      <div className="form-group">
        <label>Precio ($)</label>
        <input
          type="number"
          value={price}
          onChange={(e) => setPrice(e.target.value)}
          placeholder="0"
          min="0"
          step="0.01"
          required
        />
      </div>
      <button type="submit">Agregar</button>
    </form>
  );
}

function App() {
  const [products, setProducts] = React.useState(initialProducts);

  const addProduct = (product) => {
    setProducts([...products, { ...product, id: Date.now() }]);
  };

  return (
    <div className="container">
      <h1>Listado de Productos</h1>
      <ProductForm onAdd={addProduct} />
      <ProductList products={products} />
    </div>
  );
}

// Renderizado
const root = ReactDOM.createRoot(document.getElementById("root"));
root.render(<App />);