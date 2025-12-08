'''
EJERCICIO 44: Recreación de la función len
Escribe una función longitud(L) que tome como parámetro una lista de enteros L y devuelva el número de elementos
de dicha lista.

Pruebas de verificación:
>> longitud([3,6,7,"abde",[1,3,57],True])
6

>> longitud([])
0
'''

def longitud(L):
    elem = 0
    for i in L:
        elem += 1

    return elem

print(longitud([3,6,7,"abde",[1,3,57],True]))
print(longitud([]))