'''
EJERCICIO 57: Invertir el orden de las palabras
Escribir una función invertirFrase(frase) que toma una frase como parámetro e invierte el orden de las palabras
en la frase. La función debe devolver la frase con las palabras invertidas.
Nota: se considera que las palabras en una frase están separadas por espacios.

Pruebas de verificación:
>> invertirFrase("Hola a todo el mundo")
mundo el todo a Hola

>> invertirFrase("Manzana")
Manzana
'''

def invertirFrase(frase):
    palabras = frase.split(" ")
    palabras.reverse()

    return " ".join(palabras)

print(invertirFrase("Hola a todo el mundo"))
print(invertirFrase("Manzana"))
