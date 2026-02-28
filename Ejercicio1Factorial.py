#Factorial con while
def calcular_factorial(numero):
      if numero < 0:
        return None
      factorial = 1
      i = 1
      while i <= numero:
         factorial *= i
         i += 1
      return factorial

cantidad = int(input("cuantos numeros quiere ingresar: "))

#Factorial con for
for j in range(cantidad):   
    numero = int(input(f"\ningresa un numero {j+1}: "))
    resultado = calcular_factorial(numero)
    if resultado is not None:
        print(f"el factorial de {numero} es: {resultado}") 
    else:
        print(f"no se puede calcular el factorial de un número negativo: {numero}")
        
#ejercicio 3 recursion
def factorial(n):
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    if n == 0:
        return 1
    return n * factorial(n - 1) 


print("factorial(0) →", factorial(0))
print("factorial(5) →", factorial(5))
print("factorial(10) →", factorial(10))