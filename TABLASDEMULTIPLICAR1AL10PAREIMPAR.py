opcion = int(input("Seleccione la opción: 1. Pares | 2. Impares: "))

for i in range(1,11):
    print("la tabla de multiplicar del", i, "es")
    for j in range(1, 10):
        resultado = i * j
        if opcion == 1:
            if resultado %2 == 0:
                print(i ,"x", j ,"=", resultado)
        if opcion == 2:
            if resultado %2 != 0:
                print(i ,"x", j ,"=", resultado)
