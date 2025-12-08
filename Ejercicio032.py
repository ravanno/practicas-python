'''
EJERCICIO 32
Escribir un programa que cree la variable L y le asigne la lista [3,6,9,12,15,18,21,24].
Luego crear una nueva lista L1 mediante una comprensión de lista que contenga los números L dividos por 3.
El programa debe mostrar la lista L1 en la consola.
'''

L = [3, 6, 9, 12, 15, 18, 21, 24]
L1 = [x/3 for x in L]
print(L1)