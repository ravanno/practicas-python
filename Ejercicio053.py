'''
EJERCICIO 53: Presencia de una vocal en una cadena
Escribir una función llamada presenciaVocal(frase) que tome como parámetro una frase y verifique si contiene
una vocal o no. Si la frase contiene una vocal, la función devuelve True, de lo contrario devuelve False.

Pruebas de verificación:
>> presenciaVocal("Voy a darme una ducha")
True

>> presenciaVcoal("rbhpm")
False
'''

def presenciaVocal(frase):
    vocales = ["a", "e", "i", "o", "u"]
    vocal = False
    for letra in frase:
        if letra in vocales:
            vocal = True
    return vocal

print(presenciaVocal("Voy a darme una ducha"))
print(presenciaVocal("rbhpm"))