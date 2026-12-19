from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Creamos el servicio principal y los objetos de ejemplo.
    restaurante = Restaurante('Sabores Amazónicos')
    producto1 = Producto('P001', 'Maito de pescado', 'Plato fuerte', 5.50)
    producto2 = Producto('P002', 'Jugo de guayusa', 'Bebida', 1.50)
    producto3 = Producto('P003', 'Ensalada de frutas', 'Postre', 2.50)
    cliente1 = Cliente('C001', 'Ana Pérez', 1)
    cliente2 = Cliente('C002', 'Luis Torres', 2)

    # Registramos los objetos en el restaurante.
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)
    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # Mostramos los datos registrados en la consola.
    print('=' * 45)
    print(f'RESTAURANTE: {restaurante.nombre}')
    print('=' * 45)
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()
    restaurante.mostrar_resumen()


# Ejecuta el programa únicamente cuando se inicia este archivo.
if __name__ == '__main__':
    main()
