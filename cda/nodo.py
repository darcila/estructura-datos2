class Nodo:
    """Nodo básico para estructuras de datos enlazadas (listas, colas, pilas).

    Attributes:
        dato: El valor almacenado en el nodo.
        siguiente: Referencia al siguiente nodo en la estructura.
    """

    def __init__(self, dato=None, siguiente=None):
        self.dato = dato
        self.siguiente = siguiente

    def __repr__(self) -> str:
        return f"Nodo({self.dato!r})"

    def __str__(self) -> str:
        return str(self.dato)
