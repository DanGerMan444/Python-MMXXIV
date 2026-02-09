primos = []
numb = 2
while len(primos) < 10:
    es_primo = all(numb % i != 0 for i in range(2,int(numb **0.5)+1))
    if es_primo:
        primos.append(numb)
        numb += 1
print("los primeros 10 numeros primos son: ", primos)