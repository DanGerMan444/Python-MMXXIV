numb = (input("por favor ingresa un numero entero"))
suma_digitos = sum(int(digito) for digito in numb if digito.isdigit())
print("la suma de los digitos de tu numbero es: ", suma_digitos)