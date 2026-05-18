# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz de artículos
inventario = [
    [101, "Cuadernos", 10, 20],
    [102, "Lápices", 50, 30],
    [103, "Borradores", 5, 15],
    [104, "Marcadores", 8, 10],
    [105, "Colores", 25, 25]
]

print("LISTA DE PEDIDOS")
print("---------------------------")

# Recorrer la matriz
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("---------------------------")