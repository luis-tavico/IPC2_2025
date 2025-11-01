from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Base de datos simulada
productos = [
    {
        "id": 1,
        "nombre": "Leche Entera",
        "categoria": "Lácteos",
        "descripcion": "Leche entera pasteurizada",
        "precio": 7.50,
        "stock": 120,
        "fecha_vencimiento": "2025-08-15"
    },
    {
        "id": 2,
        "nombre": "Pan Bimbo",
        "categoria": "Panadería",
        "descripcion": "Pan blanco de caja",
        "precio": 12.00,
        "stock": 60,
        "fecha_vencimiento": "2025-07-25"
    }
]

# Función para validar los datos
def validar_producto(data):
    campos_requeridos = ["nombre", "categoria", "descripcion", "precio", "stock"]
    errores = []

    for campo in campos_requeridos:
        if campo not in data:
            errores.append(f"Campo requerido: {campo}")
    if "precio" in data and not isinstance(data["precio"], (int, float)):
        errores.append("El campo 'precio' debe ser numérico.")
    if "stock" in data and not isinstance(data["stock"], int):
        errores.append("El campo 'stock' debe ser un entero.")
    if "fecha_vencimiento" in data:
        try:
            datetime.strptime(data["fecha_vencimiento"], "%Y-%m-%d")
        except ValueError:
            errores.append("El campo 'fecha_vencimiento' debe tener formato YYYY-MM-DD.")

    return errores

# Obtener todos los productos
@app.route('/productos', methods=['GET'])
def obtener_productos():
    return jsonify(productos)

# Obtener un solo producto por ID
@app.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    producto = next((p for p in productos if p["id"] == id), None)
    if producto:
        return jsonify(producto)
    return jsonify({"error": "Producto no encontrado"}), 404

# Crear un nuevo producto
@app.route('/productos', methods=['POST'])
def crear_producto():
    data = request.json
    errores = validar_producto(data)
    if errores:
        print(errores)
        return jsonify({"errores": errores}), 400

    nuevo_producto = {
        "id": len(productos) + 1,
        "nombre": data["nombre"],
        "categoria": data["categoria"],
        "descripcion": data["descripcion"],
        "precio": data["precio"],
        "stock": data["stock"],
        "fecha_vencimiento": data.get("fecha_vencimiento")
    }
    productos.append(nuevo_producto)
    return jsonify(nuevo_producto), 201

# Actualizar un producto existente
@app.route('/productos/<int:id>', methods=['PUT'])
def actualizar_producto(id):
    data = request.json
    producto = next((p for p in productos if p["id"] == id), None)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404

    errores = validar_producto(data)
    if errores:
        return jsonify({"errores": errores}), 400

    producto.update({
        "nombre": data["nombre"],
        "categoria": data["categoria"],
        "descripcion": data["descripcion"],
        "precio": data["precio"],
        "stock": data["stock"],
        "fecha_vencimiento": data.get("fecha_vencimiento")
    })
    return jsonify(producto)

# Eliminar un producto
@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    global productos
    producto = next((p for p in productos if p["id"] == id), None)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404
    productos = [p for p in productos if p["id"] != id]
    return jsonify({"message": "Producto eliminado"}), 200

if __name__ == '__main__':
    app.run(port=5000, debug=True)