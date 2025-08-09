from flask import Flask, request, jsonify
import sqlite3
from flask_cors import CORS
from database import inicializar_db, obtener_conexion
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
CORS(app)

inicializar_db()

@app.route("/productos", methods=["GET"])
def obtener_productos():
    conn = obtener_conexion()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos")
    productos = [
        {"id": row[0], "nombre": row[1], "cantidad": row[2], "precio": row[3]}
        for row in cursor.fetchall()
    ]
    conn.close()
    return jsonify(productos)

@app.route("/productos", methods=["POST"])
def agregar_producto():
    datos = request.get_json()
    nombre = datos.get("nombre")
    cantidad = datos.get("cantidad")
    precio = datos.get("precio")

    if not nombre or cantidad is None or precio is None:
        return jsonify({"error": "Todos los campos son obligatorios"}), 400

    try:
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO productos (nombre, cantidad, precio) VALUES (?, ?, ?)", 
                       (nombre, cantidad, precio))
        conn.commit()
        conn.close()
        return jsonify({"mensaje": "Producto agregado correctamente"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/productos/<int:id>", methods=["PUT"])
def actualizar_producto(id):
    datos = request.get_json()
    cantidad = datos.get("cantidad")

    if cantidad is None:
        return jsonify({"error": "Debe proporcionar una cantidad válida"}), 400

    try:
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("UPDATE productos SET cantidad = ? WHERE id = ?", (cantidad, id))
        conn.commit()
        conn.close()
        return jsonify({"mensaje": "Producto actualizado correctamente"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/productos/<int:id>", methods=["DELETE"])
def eliminar_producto(id):
    try:
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM productos WHERE id = ?", (id,))
        conn.commit()
        conn.close()
        return jsonify({"mensaje": "Producto eliminado correctamente"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Campos incompletos"}), 400

    if (len(password) < 8 or
        not any(c.islower() for c in password) or
        not any(c.isupper() for c in password) or
        not any(c.isdigit() for c in password) or
        not any(c in "!@#$%^&*()_+-=[]{},.?" for c in password)):
        return jsonify({"error": "Contraseña débil"}), 400

    hashed = generate_password_hash(password)

    try:
        with obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO usuarios (username, password) VALUES (?, ?)", (username, hashed))
            conn.commit()
        return jsonify({"mensaje": "Usuario registrado exitosamente"}), 201
    except:
        return jsonify({"error": "El usuario ya existe"}), 400

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    with obtener_conexion() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT password FROM usuarios WHERE username = ?", (username,))
        result = cursor.fetchone()

    if result and check_password_hash(result[0], password):
        return jsonify({"mensaje": "Login correcto"}), 200
    else:
        return jsonify({"error": "Usuario o contraseña inválidos"}), 401

if __name__ == "__main__":
    app.run(debug=True)
