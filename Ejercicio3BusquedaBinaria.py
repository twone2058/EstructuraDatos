#while
def while_busqueda(lista, num):
    inicio = 0
    fin = len(lista) - 1
    while inicio <= fin:
        mid = (inicio + fin) // 2
        if lista[mid] == num:
            return mid
        elif num < lista[mid]:
            fin = mid - 1
        else:
            inicio = mid + 1
    return -1

print(while_busqueda([3,7,11,15,20,25,33,41,58,76], 25))

#for
def for_busqueda(lista, num):
    inicio = 0
    fin = len(lista) - 1
    for i in range(len(lista)):
        if inicio > fin:
            return -1
        mid = (inicio + fin) // 2
        if lista[mid] == num:
            return mid
        elif num < lista[mid]:
            fin = mid - 1
        else:
            inicio = mid + 1
    return -1

print(for_busqueda([3,7,11,15,20,25,33,41,58,76], 11))

#recursiva
def buscar(lista, num, inicio, fin):
    if inicio > fin:
        return -1
    mid = (inicio + fin) // 2
    if lista[mid] == num:
        return mid
    elif num < lista[mid]:
        return buscar(lista, num, inicio, mid - 1)
    else:
        return buscar(lista, num, mid + 1, fin)

def busqueda_recursiva(lista, num):
    return buscar(lista, num, 0, len(lista) - 1)

numeros = [3,7,11,15,20,25,33,41,58,76]
print(busqueda_recursiva(numeros, 58))