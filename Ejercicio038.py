'''
EJERCICIO 38: Eliminación de duplicados
Escribe una función eliminarDuplicados(L) que tome una lista de enteros L como parámetro y devuelva la lista L
sin elementos duplicados en orden ascendente.

Pruebas de verificación:
>> eliminarDuplicados([0,3,5,7,3,5,1,-1])
[-1,0,1,3,5,7]

>> eliminarDuplicados([0,5,9,10,3.2,1,-3])
[-3,0,1,3.2,5,9,10]
'''

def eliminarDuplicados(lista):
    L = []
    for l in lista:
        if l not in L:
            L.append(l)

    L.sort()
    return L

print(eliminarDuplicados([0,3,5,7,3,5,1,-1]))
print(eliminarDuplicados([0,5,9,10,3.2,1,-3]))