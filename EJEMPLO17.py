numb = int(input("ingresa el numero para sacar factorial: "))
factorial = 1
for i in range(1, numb +1):
    factorial *= i
print("el factorial de ", numb, "es", factorial)