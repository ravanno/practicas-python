'''
EJERCICIO 43: Recreación de la función min
Escribe una función minimo(L) que tome una lista de enteros L como parámetro y devuelva el valor más pequeño.

Pruebas de verificación:
>> minimo([-9,2,4,1,8])
-9

>> minimo([-3,1,7,6,2,3])
-3
'''

def minimo(L):
    min = L[0]

    for i in L:
        if i < min:
            min = i

    return min

print(minimo([-9,2,4,1,8]))
print(minimo([-3,1,7,6,2,3]))