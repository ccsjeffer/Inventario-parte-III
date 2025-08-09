from flask import Blueprint, request, jsonify
from database import obtener_conexion
from models import Producto

routes = Blueprint('routes', __name__)

@routes.route('/productos', methods=['GET'])
def obtener_productos():
    """Devuelve todos los productos en formato JSON."""
    with obtener_conexion() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM productos")
        productos = [Producto(*row).to_dict() for row in cursor.fetchall()]
    return jsonify(productos)

@routes.route('/agregar', methods=['POST'])
def agregar_producto():
    """Agrega un nuevo producto a la base de datos."""
    datos = request.json
    if not all(k in datos for k in ("nombre", "cantidad", "precio")):
        return jsonify({"error": "Faltan datos"}), 400
    
    with obtener_conexion() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO productos (nombre, cantidad, precio) VALUES (?, ?, ?)",
                       (datos["nombre"], datos["cantidad"], datos["precio"]))
        conn.commit()
    return jsonify({"mensaje": "Producto agregado"}), 201

@routes.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_producto(id):
    """Actualiza la cantidad de un producto."""
    datos = request.json
    if "cantidad" not in datos:
        return jsonify({"error": "Falta cantidad"}), 400

    with obtener_conexion() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE productos SET cantidad = ? WHERE id = ?", (datos["cantidad"], id))
        conn.commit()
    return jsonify({"mensaje": "Producto actualizado"}), 200

@routes.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    """Elimina un producto de la base de datos."""
    with obtener_conexion() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM productos WHERE id = ?", (id,))
        conn.commit()
    return jsonify({"mensaje": "Producto eliminado"}), 200
