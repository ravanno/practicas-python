'''
EJERCICIO 46: Divisores de un número entero
Escribe una función divisor(n) que tome un entero n como parámetro y devuelva una lista que contenga todos los
divisores positivos de n en forma ascendente.

Pruebas de verificación:
>> divisor(3)
[1,3]

>> divisor(9)
[1,2,9]
'''

def divisor(n):
    resultado = []

    for i in range(1, n+1):
        if n % i == 0:
            resultado.append(i)

    return resultado

print(divisor(3))
print(divisor(9))