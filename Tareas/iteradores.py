#Generador básico
def itere():
    yield 1
    yield 2
    yield 3

#Generador de rango con ciclo while
def rango(i, n):
    while i <= n:
        yield i
        i += 1

#Generador de rango recursivo con yield from
def rangorec(i, n):
    if i <= n:
        yield i
        yield from rangorec(i + 1, n)

# Bloque de pruebas
if __name__ == "__main__":
    print("--- Prueba itere() ---")
    for i in itere():
        print(i)

    print("\n--- Prueba tipo de objeto ---")
    print(itere())

    print("\n--- Prueba rango(2, 4) ---")
    for i in rango(2, 4):
        print(i)

    print("\n--- Prueba rangorec(2, 4) ---")
    for i in rangorec(2, 4):
        print(i)
        