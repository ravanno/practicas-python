'''
EJERCICIO 60: Cálculo del máximo comúm divisor
Escribir una función calculoMCD(a,b) que tome como parámetros dos enteros a y b, y calcule el máximo común divisor
utilizando el algoritmo de Euclides.
Recordatorio: La división euclidianda de a por b se escribe como sigue:
a = b*q + r, donde q es el cociente y r es el resto de la división.

Pruebas de verificación:
>> calculoMCD(3,5)
1

>> calculoMCD(5,15)
5
'''

def calculoMCD(a,b):
    a = abs(a)
    b = abs(b)
    if b > a:
        a, b = b, a

    while b:
        a, b = b, a % b

    return a


print(calculoMCD(3,5))
print(calculoMCD(5,15))