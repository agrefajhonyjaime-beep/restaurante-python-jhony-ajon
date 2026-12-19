class Producto:
    """Representa un producto disponible en el restaurante."""

    def __init__(self, codigo, nombre, categoria, precio):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self):
        return f'{self.codigo} | {self.nombre} | {self.categoria} | ${self.precio:.2f}'
