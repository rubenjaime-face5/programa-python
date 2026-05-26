# ============================================================
#  Fundamentos de Programación - UNAD (213022)
#  Fase 5 - Evaluación Final POA
#  Problema 3: Auditoría de Inventario
# ============================================================

# ----------------------------------------------------------
# MÓDULO: calcular_pedido
# Determina la cantidad exacta a pedir para un artículo.
# Parámetros:
#   stock_actual   -> cantidad disponible actualmente
#   stock_minimo   -> cantidad mínima requerida
# Retorna:
#   cantidad a pedir (0 si el stock es suficiente)
# ----------------------------------------------------------
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# ----------------------------------------------------------
# MÓDULO: generar_informe
# Recorre la matriz de inventario y muestra el informe
# de pedidos para cada artículo.
# Parámetro:
#   inventario -> lista de listas con los datos del almacén
# ----------------------------------------------------------
def generar_informe(inventario):
    print("=" * 55)
    print("       INFORME DE AUDITORÍA DE INVENTARIO")
    print("=" * 55)
    print(f"{'Código':<10} {'Nombre':<20} {'Stock A.':<10} {'Stock M.':<10} {'A Pedir'}")
    print("-" * 55)

    hay_pedidos = False

    for articulo in inventario:
        codigo       = articulo[0]
        nombre       = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

        print(f"{codigo:<10} {nombre:<20} {stock_actual:<10} {stock_minimo:<10} {cantidad_pedir}")

        if cantidad_pedir > 0:
            hay_pedidos = True

    print("-" * 55)

    # Resumen de pedidos
    print("\n  LISTA DE PEDIDOS NECESARIOS:")
    print("-" * 35)
    pedidos_encontrados = False

    for articulo in inventario:
        cantidad_pedir = calcular_pedido(articulo[2], articulo[3])
        if cantidad_pedir > 0:
            print(f"  - {articulo[1]}: pedir {cantidad_pedir} unidades")
            pedidos_encontrados = True

    if not pedidos_encontrados:
        print("  No se requieren pedidos. Inventario OK.")

    print("=" * 55)


# ----------------------------------------------------------
# DATOS INICIALES: Matriz de inventario
# Formato: [Código, Nombre, Stock Actual, Stock Mínimo]
# ----------------------------------------------------------
inventario = [
    ["ART-001", "Resma papel A4",    30,  50],
    ["ART-002", "Tóner impresora",    5,   5],
    ["ART-003", "Bolígrafos azules",  8,  20],
    ["ART-004", "Carpetas archivad.", 12,  10],
    ["ART-005", "Memorias USB 16GB",  0,   8],
    ["ART-006", "Marcadores perm.",   3,  15],
    ["ART-007", "Cinta adhesiva",    25,  10],
]

# ----------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------
generar_informe(inventario)
