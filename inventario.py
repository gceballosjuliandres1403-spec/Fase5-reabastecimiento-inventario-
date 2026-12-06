# ------------------------------------------------------------
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Problema 3: Reabastecimiento de inventario
# Estudiante: Julian Andres Guarnizo Ceballos
# ------------------------------------------------------------

# Matriz de inventario:
# [Codigo del articulo, Nombre del articulo, Stock actual, Stock minimo requerido]

inventario = [
    ["A001", "Parlantes", 5, 10],
    ["A002", "Microfonos", 12, 8],
    ["A003", "Cables", 3, 15],
    ["A004", "Consolas", 7, 10],
    ["A005", "Luces LED", 20, 15]
]


def calcular_reabastecimiento(stock_actual, stock_minimo):
    """
    Calcula la cantidad que se debe solicitar para un articulo.

    Si el stock actual es menor que el stock minimo, retorna
    la diferencia. En caso contrario, retorna cero.
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


def generar_informe(matriz_inventario):
    """Muestra el informe de reabastecimiento de todos los articulos."""
    print("=" * 68)
    print("             INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 68)
    print(f"{'CODIGO':<10}{'ARTICULO':<20}{'STOCK':>10}{'MINIMO':>10}{'PEDIR':>10}")
    print("-" * 68)

    total_solicitar = 0

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_reabastecimiento(
            stock_actual, stock_minimo
        )
        total_solicitar += cantidad_pedir

        print(
            f"{codigo:<10}{nombre:<20}{stock_actual:>10}"
            f"{stock_minimo:>10}{cantidad_pedir:>10}"
        )

    print("-" * 68)
    print(f"TOTAL DE UNIDADES A SOLICITAR: {total_solicitar}")
    print("=" * 68)


if __name__ == "__main__":
    generar_informe(inventario)
