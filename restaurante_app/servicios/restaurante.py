from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Administra los productos y clientes del sistema."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto: Producto):
        # Almacena el objeto en la lista de productos.
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print('\nPRODUCTOS DISPONIBLES')
        print('-' * 45)
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print('\nCLIENTES REGISTRADOS')
        print('-' * 45)
        for cliente in self.clientes:
            print(cliente)

    def mostrar_resumen(self):
        print(f'\nTotal de productos: {len(self.productos)}')
        print(f'Total de clientes: {len(self.clientes)}')
