def generar_fibonacci(n, callback):
    a, b = 0, 1
    for _ in range(n):
        callback(a)  # Aquí ejecutamos la función que recibimos
        a, b = b, a + b

# Definimos una función simple para usar como callback
def imprimir_con_estilo(valor):
    print(f"Siguiente número: {valor}")

# Ejecutamos pasando la función como argumento
generar_fibonacci(5, imprimir_con_estilo)