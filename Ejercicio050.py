'''
EJERCICIO 50: Concatenación de diccionarios
Escribe una función concatDicc(d1,d2) que tome dos diccionarios d1 y d2 como parámetros y devuelva la concatenación
de estos dos diccionarios d1 y d2.

Pruebas de verificación:
>> concatDicc({"a":3, "b":6}, {"c":2, "d":-1})
{"a":3, "b":6, "c":2, "d":-1}

>> concatDicc({"d":[2.9,4.1]}, {"p":[]})
{"d":[2.9,4.1], "p":[]}
'''

def concatDicc(d1, d2):
    d1.update(d2)

    return d1

print(concatDicc({"a":3, "b":6}, {"c":2, "d":-1}))
print(concatDicc({"d":[2.9,4.1]}, {"p":[]}))