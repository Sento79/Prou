import React, { useState, useEffect } from 'react';
import './ProductForm.css';

function ProductForm({ onAddProduct, onUpdateProduct, editingProduct, onCancelEdit }) {
  const [name, setName] = useState('');
  const [quantity, setQuantity] = useState('');
  const [description, setDescription] = useState('');

  useEffect(() => {
    if (editingProduct) {
      setName(editingProduct.name);
      setQuantity(editingProduct.quantity);
      setDescription(editingProduct.description || '');
    } else {
      setName('');
      setQuantity('');
      setDescription('');
    }
  }, [editingProduct]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!name || !quantity) {
      alert('Nombre y cantidad son obligatorios.');
      return;
    }

    const productData = {
      name,
      quantity: parseInt(quantity, 10),
      description,
    };

    if (editingProduct) {
      onUpdateProduct({ ...productData, id: editingProduct.id });
    } else {
      onAddProduct(productData);
    }

    // Reset form
    setName('');
    setQuantity('');
    setDescription('');
    if (editingProduct && onCancelEdit) {
        onCancelEdit(); // Limpia el estado de edición en App.js
    }
  };

  return (
    <form onSubmit={handleSubmit} className="product-form">
      <h2>{editingProduct ? 'Editar Consumible' : 'Agregar Nuevo Consumible'}</h2>
      <div className="form-group">
        <label htmlFor="name">Nombre:</label>
        <input
          type="text"
          id="name"
          value={name}
          onChange={(e) => setName(e.target.value)}
          required
        />
      </div>
      <div className="form-group">
        <label htmlFor="quantity">Cantidad:</label>
        <input
          type="number"
          id="quantity"
          value={quantity}
          onChange={(e) => setQuantity(e.target.value)}
          required
          min="0"
        />
      </div>
      <div className="form-group">
        <label htmlFor="description">Descripción (Opcional):</label>
        <textarea
          id="description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
      </div>
      <div className="form-actions">
        <button type="submit" className="submit-btn">
          {editingProduct ? 'Actualizar' : 'Agregar'}
        </button>
        {editingProduct && (
          <button type="button" onClick={onCancelEdit} className="cancel-btn">
            Cancelar
          </button>
        )}
      </div>
    </form>
  );
}

export default ProductForm;
