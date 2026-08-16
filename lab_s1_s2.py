# Sesion 1
class ArregloEstatico:
    """Estructura estatica: tamano fijo.

    Al superar la capacidad NO crece: lanza un error.
    """

    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.datos = []

    def insertar(self, valor):
        if len(self.datos) == self.capacidad:
            raise OverflowError("Arreglo lleno: la estructura estatica no crece")
        self.datos.append(valor)


class ListaDinamica:
    """Estructura dinamica: sin limite.

    Al superar cualquier tamano NO hay error: crece sola.
    """

    def __init__(self):
        self.datos = []

    def insertar(self, valor):
        self.datos.append(valor)


# Prueba
estatico = ArregloEstatico(3)
for i in [10, 20, 30, 40]:
    try:
        estatico.insertar(i)
        print("Estatico ->", estatico.datos)
    except OverflowError as e:
        print("Estatico -> ERROR:", e)

dinamica = ListaDinamica()
for i in [10, 20, 30, 40]:
    dinamica.insertar(i)
    print("Dinamica ->", dinamica.datos)


# Sesion 2
