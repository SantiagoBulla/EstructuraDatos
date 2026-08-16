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
def invertir_arreglo(arreglo):
    """Devuelve el arreglo al reves recorriendolo de atras hacia adelante."""
    invertido = []
    # range(len(arreglo) - 1, -1, -1): inicia en el ultimo indice,
    # se detiene antes de -1 y retrocede de 1 en 1 (-1).
    for i in range(len(arreglo) - 1, -1, -1):
        invertido.append(arreglo[i])
    return invertido


def eliminar_duplicados(arreglo):
    """Devuelve el arreglo sin repetidos, comparando uno por uno."""
    sin_duplicados = []
    for valor in arreglo:
        repetido = False
        for guardado in sin_duplicados:
            if guardado == valor:
                repetido = True
        if not repetido:
            sin_duplicados.append(valor)
    return sin_duplicados


# Prueba invertir_arreglo
print("--- INVERTIR ARREGLO ---")
caso1 = [1, 2, 3, 4, 5]
print("caso 1:", caso1, "->", invertir_arreglo(caso1))

caso2 = ["a", "b", "c"]
print("caso 2:", caso2, "->", invertir_arreglo(caso2))

# Prueba eliminar_duplicados
print("\n--- ELIMINAR DUPLICADOS ---")
caso3 = [1, 2, 2, 3, 1, 4, 3]
print("caso 3:", caso3, "->", eliminar_duplicados(caso3))

caso4 = ["rojo", "azul", "rojo", "verde", "azul"]
print("caso 4:", caso4, "->", eliminar_duplicados(caso4))
