#FUNCION RECURSIVA
def suma_digitos(n):
    if n < 10:
        return n
    return (n % 10) + suma_digitos(n // 10)
print(suma_digitos(123))

#While
def suma_digitos_while(n):
    suma = 0
    while n > 0:
        suma += n % 10
        n = n // 10
    return suma
print(suma_digitos_while(123))

# for
def suma_digitos_for(n):
    suma = 0
    for _ in range(n):  
        if n == 0:
            break
        suma += n % 10
        n = n // 10
    return suma

print(suma_digitos_for(123))