# estudiante: jose guillermo casas ballares
# Programa: Control de inventario y reabastecimiento
# Problema 3 - Reto 5
# Código Fuente: autoría propia

# Matriz de inventario
inventario = [
    [1001, "Mouse", 8, 15],
    [1002, "Teclado", 20, 10],
    [1003, "Monitor", 4, 8],
    [1004, "Audifonos", 12, 12],
    [1005, "Webcam", 3, 6]
]

# Funcion para calcular la cantidad que se debe pedir
def calcular_cantidad_pedir(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Funcion principal para procesar el inventario
def procesar_inventario():

    print("====================================")
    print(" SISTEMA DE CONTROL DE INVENTARIO")
    print("====================================")
    print("ARTICULO       CANTIDAD A SOLICITAR")
    print("------------------------------------")

    for articulo in inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(
            stock_actual, stock_minimo
        )

        print(nombre, ":", cantidad, "unidades")

    print("------------------------------------")
    print("Proceso finalizado correctamente.")


# Ejecucion del programa
if __name__ == "__main__":
    procesar_inventario()
