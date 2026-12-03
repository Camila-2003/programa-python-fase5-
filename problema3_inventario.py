# FASE 5 - EVALUACION FINAL POA
# Problema 3: Sistema de control de inventario y reabastecimiento

# Cada fila contiene: [codigo, nombre, stock_actual, stock_minimo]
inventario = [
    [101, "Arroz", 10, 30],
    [102, "Aceite", 25, 20],
    [103, "Azucar", 8, 15],
    [104, "Leche", 12, 25],
    [105, "Cafe", 20, 20]
]


def calcular_reabastecimiento(stock_actual, stock_minimo):
    """Devuelve las unidades necesarias para alcanzar el stock minimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reabastecimiento(matriz_inventario):
    """Recorre el inventario y muestra los articulos que deben reponerse."""
    print("=" * 48)
    print("       SISTEMA DE CONTROL DE INVENTARIO")
    print("=" * 48)
    print("\nARTICULOS QUE NECESITAN REABASTECIMIENTO")
    print("-" * 48)

    encontrados = 0

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_reabastecimiento(stock_actual, stock_minimo)

        if cantidad > 0:
            encontrados += 1
            print(f"Codigo: {codigo}")
            print(f"Articulo: {nombre}")
            print(f"Stock actual: {stock_actual}")
            print(f"Stock minimo: {stock_minimo}")
            print(f"Cantidad a solicitar: {cantidad}")
            print("-" * 48)

    if encontrados == 0:
        print("No hay articulos que necesiten reabastecimiento.")
    else:
        print(f"Total de articulos por reabastecer: {encontrados}")

    print("\nProceso finalizado.")


if __name__ == "__main__":
    mostrar_reabastecimiento(inventario)
