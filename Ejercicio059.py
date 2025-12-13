'''
EJERCICIO 59: Unión de listas sin duplicación
Escribir una función unionLista(L1,L2,L3) que toma como parámetros tres litas de enteros L1, L2 y L3, y devuelve
una lista en orden ascendente que representa la unión de estas tres listas sin duplicación de números.

Pruebas de verificación:
>> unionLista([3,6,9,3],[1,0,3],[12,6,0])
[0,1,3,6,9,12]

>> unionLista([7,44,-3],[],[7,2,7])
[-3,2,7,44]
'''
from wsgiref.util import request_uri


def unionLista(L1,L2,L3):
    lista = []
    for i in L1:
        if i not in lista:
            lista.append(i)

    for i in L2:
        if i not in lista:
            lista.append(i)

    for i in L3:
        if i not in lista:
            lista.append(i)

    lista.sort()

    return lista

print(unionLista([3,6,9,3],[1,0,3],[12,6,0]))
print(unionLista([7,44,-3],[],[7,2,7]))
