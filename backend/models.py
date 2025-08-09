class Producto:
    """Modelo de datos para un producto."""
    def __init__(self, id, nombre, cantidad, precio):
        self.id = id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def to_dict(self):
        """Convierte el objeto en un diccionario."""
        return {"id": self.id, "nombre": self.nombre, "cantidad": self.cantidad, "precio": self.precio}
