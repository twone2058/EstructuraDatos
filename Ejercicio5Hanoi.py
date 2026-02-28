def hanoi_recursiva(n, origen, destino, auxiliar):
    if n == 0:
        return
    hanoi_recursiva(n-1, origen, auxiliar, destino)
    print("Mover disco", n, "de", origen, "a", destino)
    hanoi_recursiva(n-1, auxiliar, destino, origen)

print("--- recursiva ---")
hanoi_recursiva(3, "A", "C", "B")
print("total movimientos:", 2**3 - 1)

def hanoi_while(n, origen, destino, auxiliar):
    if n == 0:
        return
    hanoi_while(n-1, origen, auxiliar, destino)
    contador = n
    while contador == n:
        print("Mover disco", n, "de", origen, "a", destino)
        contador = contador + 1
    hanoi_while(n-1, auxiliar, destino, origen)

print("--- while ---")
hanoi_while(3, "A", "C", "B")
print("total movimientos:", 2**3 - 1)

def hanoi_for(n, origen, destino, auxiliar):
    if n == 0:
        return
    hanoi_for(n-1, origen, auxiliar, destino)
    for i in range(1):
        print("Mover disco", n, "de", origen, "a", destino)
    hanoi_for(n-1, auxiliar, destino, origen)

print("--- for ---")
hanoi_for(3, "A", "C", "B")
print("total movimientos:", 2**3 - 1)