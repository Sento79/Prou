import React from 'react';
import ProductItem from './ProductItem';
import './ProductList.css';

function ProductList({ products, onDeleteProduct, onEditProduct }) {
  if (products.length === 0) {
    return <p className="no-products">No hay consumibles en el almacén.</p>;
  }

  return (
    <div className="product-list-container">
      <h2>Lista de Consumibles</h2>
      <table className="product-table">
        <thead>
          <tr>
            <th>Nombre</th>
            <th>Descripción</th>
            <th>Cantidad</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          {products.map((product) => (
            <ProductItem
              key={product.id}
              product={product}
              onDeleteProduct={onDeleteProduct}
              onEditProduct={onEditProduct}
            />
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default ProductList;
