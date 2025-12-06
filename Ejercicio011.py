'''
EJERCICIO 11: Números pares
Escribir la instrucción que permite crear una lista de números pares del
1 al 10 con una comprensión de lista.
'''

lista = [num for num in range(1, 11) if num % 2 == 0]
print(lista)
