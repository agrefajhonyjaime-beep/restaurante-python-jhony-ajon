# Sistema de gestión de restaurante

**Estudiante:** Jhony Jaime Ajón Grefa  
**Universidad:** Universidad Estatal Amazónica  
**Asignatura:** Programación Orientada a Objetos  
**Actividad:** Taller práctico - Semana 4

## Descripción
Sistema básico de gestión del restaurante ficticio Sabores Amazónicos, desarrollado en Python mediante programación orientada a objetos. Permite registrar productos y clientes en memoria y mostrar sus datos en consola. Los datos son ejemplos; no utiliza una base de datos ni un menú interactivo.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
README.md
```

- `producto.py`: define la clase Producto, con código, nombre, categoría y precio.
- `cliente.py`: define la clase Cliente, con código, nombre y mesa.
- `restaurante.py`: define la clase Restaurante, que administra las listas de productos y clientes mediante métodos de registro y consulta.
- `main.py`: importa las clases, crea los objetos y demuestra el funcionamiento del sistema.

## Conceptos aplicados
Los constructores `__init__` inicializan los atributos de cada objeto. El método `__str__` de Producto y Cliente permite mostrar sus datos como texto al utilizar `print`. Las importaciones comunican los módulos y permiten reutilizar las clases. El servicio Restaurante almacena los objetos en listas.

## Ejecución
Se requiere Python 3. Desde la raíz del repositorio, ejecutar:

```bash
python restaurante_app/main.py
```

En Windows también se puede utilizar `py restaurante_app/main.py`. No se requieren librerías externas. Se mostrarán tres productos y dos clientes de ejemplo.

## Reflexión
La modularización permite organizar el código en archivos con responsabilidades específicas. Separar los modelos de los servicios y del archivo principal facilita la comprensión, el mantenimiento y la reutilización del software. Esta estructura permite modificar una clase sin tener que reorganizar todo el programa y facilita incorporar nuevas funcionalidades en el futuro.
