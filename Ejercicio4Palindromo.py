def es_palindromo(texto):
    texto = texto.replace(" ", "").lower()
    if len(texto) <= 1:
        return True
    if texto[0] != texto[-1]:
        return False
    return es_palindromo(texto[1:-1])

print(es_palindromo("anita"))
print(es_palindromo("racecar"))
print(es_palindromo("python"))
print(es_palindromo("A man a plan"))

def es_palindromo_while(texto):
    texto = texto.replace(" ", "").lower()
    while len(texto) > 1:
        if texto[0] != texto[-1]:
            return False
        texto = es_palindromo_while_helper(texto[1:-1])
        if type(texto) == bool:
            return texto
    return True

def es_palindromo_while_helper(texto):
    if len(texto) <= 1:
        return True
    return texto

print(es_palindromo_while("anita"))
print(es_palindromo_while("racecar"))
print(es_palindromo_while("python"))
print(es_palindromo_while("A man a plan"))

def es_palindromo_for(texto):
    texto = texto.replace(" ", "").lower()
    for i in range(len(texto) // 2):
        if texto[i] != texto[-(i+1)]:
            return False
        resultado = es_palindromo_for_helper(texto[i+1:-(i+1)])
        if type(resultado) == bool:
            return resultado
    return True

def es_palindromo_for_helper(texto):
    if len(texto) <= 1:
        return True
    return texto

print(es_palindromo_for("anita"))
print(es_palindromo_for("racecar"))
print(es_palindromo_for("python"))
print(es_palindromo_for("A man a plan"))