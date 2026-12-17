"""Avance 1 (S2): formulación del diagnóstico como problema de búsqueda.

TODO: definir el estado inicial, los operadores (inspecciones con su costo)
y la prueba de meta (falla identificada).
"""

ESTADO_INICIAL = None   # TODO
OPERADORES = {}         # TODO: {"medir_torque": costo, ...}


def es_meta(estado) -> bool:
    """TODO: devolver True cuando la falla ya está identificada."""
    return False


def sucesores(estado):
    """TODO: devolver una lista de (operador, nuevo_estado, costo)."""
    return []
