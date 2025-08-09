document.addEventListener("DOMContentLoaded", function () {
    cargarProductos();
});

const apiUrl = "http://127.0.0.1:5000/productos"; // Ruta de la API Flask

// Función para obtener productos de la base de datos y mostrarlos en la tabla
function cargarProductos() {
    fetch(apiUrl)
        .then(response => response.json())
        .then(data => {
            const tablaProductos = document.getElementById("tablaProductos");
            tablaProductos.innerHTML = ""; // Limpiar la tabla antes de actualizar

            data.forEach(producto => {
                const fila = document.createElement("tr");
                fila.innerHTML = `
                    <td>${producto.id}</td>
                    <td>${producto.nombre}</td>
                    <td>${producto.cantidad}</td>
                    <td>${producto.precio}</td>
                    <td>
                        <button class="btn btn-warning btn-sm" onclick="actualizarProducto(${producto.id})">Editar</button>
                        <button class="btn btn-danger btn-sm" onclick="eliminarProducto(${producto.id})">Eliminar</button>
                    </td>
                `;
                tablaProductos.appendChild(fila);
            });
        })
        .catch(error => console.error("Error al cargar productos:", error));
}

// Función para agregar un nuevo producto
function agregarProducto() {
    const nombre = document.getElementById("nombre").value.trim();
    const cantidad = document.getElementById("cantidad").value.trim();
    const precio = document.getElementById("precio").value.trim();

    if (!nombre || !cantidad || !precio) {
        alert("Por favor, completa todos los campos.");
        return;
    }

    const nuevoProducto = {
        nombre: nombre,
        cantidad: parseInt(cantidad),
        precio: parseFloat(precio)
    };

    fetch(apiUrl, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(nuevoProducto)
    })
    .then(response => response.json())
    .then(data => {
        alert(data.mensaje || "Producto agregado correctamente.");
        document.getElementById("nombre").value = "";
        document.getElementById("cantidad").value = "";
        document.getElementById("precio").value = "";
        cargarProductos(); // Refrescar la lista de productos
    })
    .catch(error => console.error("Error al agregar producto:", error));
}

// Función para eliminar un producto
function eliminarProducto(id) {
    if (!confirm("¿Estás seguro de eliminar este producto?")) {
        return;
    }

    fetch(`${apiUrl}/${id}`, {
        method: "DELETE"
    })
    .then(response => response.json())
    .then(data => {
        alert(data.mensaje || "Producto eliminado correctamente.");
        cargarProductos(); // Refrescar la lista de productos
    })
    .catch(error => console.error("Error al eliminar producto:", error));
}

// Función para actualizar la cantidad de un producto
function actualizarProducto(id) {
    const nuevaCantidad = prompt("Ingrese la nueva cantidad:");

    if (nuevaCantidad === null || nuevaCantidad.trim() === "" || isNaN(nuevaCantidad)) {
        alert("Cantidad inválida.");
        return;
    }

    fetch(`${apiUrl}/${id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ cantidad: parseInt(nuevaCantidad) })
    })
    .then(response => response.json())
    .then(data => {
        alert(data.mensaje || "Producto actualizado correctamente.");
        cargarProductos(); // Refrescar la lista de productos
    })
    .catch(error => console.error("Error al actualizar producto:", error));
}
