cadena = str(input("ingrese su cadena de texto en minusculan y sin espacios: "))
if cadena == cadena[::-1]:
    print(cadena, " es un palindromo")
else:
    print(cadena, "no es un palindromo")