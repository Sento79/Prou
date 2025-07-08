import React from 'react';
import './ProductItem.css';

function ProductItem({ product, onDeleteProduct, onEditProduct }) {
  return (
    <tr className="product-item">
      <td>{product.name}</td>
      <td>{product.description}</td>
      <td>{product.quantity}</td>
      <td className="product-actions">
        <button onClick={() => onEditProduct(product)} className="edit-btn">
          Editar
        </button>
        <button onClick={() => onDeleteProduct(product.id)} className="delete-btn">
          Eliminar
        </button>
      </td>
    </tr>
  );
}

export default ProductItem;
