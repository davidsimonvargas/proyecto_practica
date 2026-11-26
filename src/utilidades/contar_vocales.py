def contar_vocales(texto:str) ->int:
    vocales = "aeiou"
    return sum(1 for caracter in texto if caracter in vocales)
