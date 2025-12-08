'''
EJERCICIO 49: Calcular el número de valores de un diccionario
Escriba una función numValoresDicc(d) que tome un diccionario d como parámetro y devuelva el número de valores
contenidos en las listas asociadas a las claves.
Nota: A efectos de este ejercicio, consideramos que todos los valores asociados a las claves están en forma de listas.

Pruebas de verificación:
>> numValoresDicc({"a":[1,2,3], "b":[3,"p"], "c":[8]})
6

>> numValoresDicc({"Julie":[12,60.1], "Fred":[26,75.6], "David":[]})
4
'''

def numValoresDicc(d):
    valores = 0
    for key, val in d.items():
        valores += len(val)

    return valores

print(numValoresDicc({"a":[1,2,3], "b":[3,"p"], "c":[8]}))
print(numValoresDicc({"Julie":[12,60.1], "Fred":[26,75.6], "David":[]}))