def multiplicar(a, b):
    if b == 0:
        return 0
    if a == 0:
        return 0
    return a + multiplicar(a, b-1)

print(multiplicar(4,3))
print(multiplicar(7,0))
print(multiplicar(0,9))
print(multiplicar(6,6))

def multiplicar_while(a, b):
    if a == 0 or b == 0:
        return 0
    resultado = 0
    contador = b
    while contador > 0:
        resultado = resultado + multiplicar(a, 1)
        contador = contador - 1
    return resultado

print(multiplicar_while(4,3))
print(multiplicar_while(7,0))
print(multiplicar_while(0,9))
print(multiplicar_while(6,6))

def multiplicar_for(a, b):
    if a == 0 or b == 0:
        return 0
    resultado = 0
    for i in range(b):
        resultado = resultado + multiplicar(a, 1)
    return resultado

print(multiplicar_for(4,3))
print(multiplicar_for(7,0))
print(multiplicar_for(0,9))
print(multiplicar_for(6,6))