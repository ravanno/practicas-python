'''
EJERCICIO 56: Filtrado de palabras por longitud
Escribir una función llamada filtrarPalabras(frase,longitudMinima) que tome como parámetros una frase y filtre
las palabras con una longitud estrictamente menor que el parámetro longitudMinima. La función debe devolver la
misma frase sin las palabras filtradas.
Nota: se considera que las palabras en una frase están separadas por espacios.

Pruebas de verificación:
>> filtrarPalabras("Hola a todos", 4)
Hola todos

>> filtrarPalabras("¿Cuál es tu origen?", 3)
¿Cuál origen?
'''

def filtrarPalabras(frase,longitudMinima):
    res = []
    palabras = frase.split(" ")
    for palabra in palabras:
        if longitudMinima <= len(palabra):
            res.append(palabra)
            
    return " ".join(res)

print(filtrarPalabras("Hola a todos", 4))
print(filtrarPalabras("¿Cuál es tu origen?", 3))