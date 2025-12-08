'''
EJERCICIO 40: Recreación de la función max
Escribe una función maximo(L) que tome una lista de enteros como parámetro y devuelva el mayor valor.
Nota: La idea es no utilizar la función max() ya disponible en Python.

Pruebas de verificación:
>> maximo([-9,2,4,1,8])
8

>> maximo([-3,1,7,6,2,3])
7
'''

def maximo(lista):
    max = lista[0]
    for i in lista:
        if i > max:
            max = i

    return max

print(maximo([-9,2,4,1,8]))
print(maximo([-3,1,7,6,2,3]))