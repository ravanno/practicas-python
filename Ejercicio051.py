'''
EJERCICIO 51: Cálculo del factorial de un número
Escribir una función llamda calculoFactorial(n) que permita calcular el factorial de un número (en el sentido
matemático) y devuelva el resultado obtenido al final de este cálculo.

Pruebas de verificación:
>> calculoFactorial(3)
6

>> calculoFactorial(9)
362880

>> calculoFactorial(0)
1
'''

def calculoFactorial(n):
    resultado = 1
    if n == 0:
        return resultado
    else:
        for i in range(1, n+1):
            resultado *= i
    return resultado

print(calculoFactorial(3))
print(calculoFactorial(9))
print(calculoFactorial(0))