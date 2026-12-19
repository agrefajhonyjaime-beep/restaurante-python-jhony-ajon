class Cliente:
    """Representa un cliente registrado en el restaurante."""

    def __init__(self, codigo, nombre, mesa):
        self.codigo = codigo
        self.nombre = nombre
        self.mesa = mesa

    def __str__(self):
        return f'{self.codigo} | {self.nombre} | Mesa {self.mesa}'
