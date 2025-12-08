'''
EJERCICIO 45: Calcular la media de una lista
Escribe una función mediaLista(L) que tome como parámetro una lista de enteros y devuelva la media de una lista L.

Pruebas de verificación:
>> mediaLista([1,2,3,4,5,6,7])
4.0

>> mediaLista([3,0,-1,5,6,9,17])
5.571428571428571
'''

def mediaLista(L):
    elem = 0
    sum = 0

    for i in L:
        sum += i
        elem += 1

    if elem == 0:
        return 0
    else:
        return sum/elem

print(mediaLista([1,2,3,4,5,6,7]))
print(mediaLista([3,0,-1,5,6,9,17]))