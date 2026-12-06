
# Problema 3: Control de inventario

# Matriz con la información de los artículos
inventario = [
    ["A001", "Arroz", 8, 20],
    ["A002", "Aceite", 15, 10],
    ["A003", "Azúcar", 5, 15],
    ["A004", "Harina", 10, 10],
    ["A005", "Café", 3, 12]
]

# Función para calcular la cantidad que se debe solicitar
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar los resultados
print("CONTROL DE INVENTARIO")
print("----------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a solicitar:", cantidad)
    print("----------------------")
