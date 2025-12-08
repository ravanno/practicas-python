'''
EJERCICIO 37: Suma de una lista
Escribe una función calcularSuma(L) que tome una lista de enteros L como parámetros y devuelva la suma de los
valores de esta lista.

Pruebas de verificación:
>> calcularSuma([3,2,6,9,-1,5])
24

>> calcularSuma([-3,-6,0,1,2,7])
1
'''

def calcularSuma(lista):
    #return sum(lista)
    sum = 0
    for i in lista:
        sum += i

    return sum

print(calcularSuma([3,2,6,9,-1,5]))
print(calcularSuma([-3,-6,0,1,2,7]))