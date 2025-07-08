import React, { useState, useEffect } from 'react';
import './App.css';
import ProductList from './components/ProductList';
import ProductForm from './components/ProductForm';

function App() {
  const [products, setProducts] = useState([]);
  const [editingProduct, setEditingProduct] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');

  // Cargar productos desde localStorage al iniciar (simulación de persistencia)
  useEffect(() => {
    const storedProducts = JSON.parse(localStorage.getItem('products'));
    if (storedProducts) {
      setProducts(storedProducts);
    } else {
      // Datos iniciales si no hay nada en localStorage
      setProducts([
        { id: 1, name: 'Resmas de Papel A4', quantity: 10, description: 'Caja con 10 resmas' },
        { id: 2, name: 'Tóner para Impresora HP LaserJet Pro M404dn', quantity: 5, description: 'Modelo CF258A' },
        { id: 3, name: 'Bolígrafos Azules', quantity: 50, description: 'Caja de 50 unidades, punta media' },
      ]);
    }
  }, []);

  // Guardar productos en localStorage cuando cambian
  useEffect(() => {
    localStorage.setItem('products', JSON.stringify(products));
  }, [products]);

  const addProduct = (product) => {
    setProducts([...products, { ...product, id: Date.now() }]);
  };

  const updateProduct = (updatedProduct) => {
    setProducts(
      products.map((p) => (p.id === updatedProduct.id ? updatedProduct : p))
    );
    setEditingProduct(null);
  };

  const deleteProduct = (productId) => {
    setProducts(products.filter((p) => p.id !== productId));
  };

  const selectProductToEdit = (product) => {
    setEditingProduct(product);
  };

  const cancelEdit = () => {
    setEditingProduct(null);
  };

  const filteredProducts = products.filter(product =>
    product.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    (product.description && product.description.toLowerCase().includes(searchTerm.toLowerCase()))
  );

  return (
    <div className="App">
      <header className="App-header">
        <h1>Control de Almacén de Consumibles</h1>
      </header>
      <main>
        <ProductForm
          onAddProduct={addProduct}
          onUpdateProduct={updateProduct}
          editingProduct={editingProduct}
          onCancelEdit={cancelEdit}
        />
        <div className="search-container">
          <input
            type="text"
            placeholder="Buscar consumibles..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="search-input"
          />
        </div>
        <ProductList
          products={filteredProducts}
          onDeleteProduct={deleteProduct}
          onEditProduct={selectProductToEdit}
        />
      </main>
      <footer className="App-footer">
        <p>&copy; {new Date().getFullYear()} Gestión de Almacén</p>
      </footer>
    </div>
  );
}

export default App;
