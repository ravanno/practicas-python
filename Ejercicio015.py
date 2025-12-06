'''
EJERCICIO 15: Comprensión de listas
Escribir un programa que cree la lista L asignándole el valor
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10] y luego crear una nueva lista L1 que recupera un
elemento de cada tres de la lista L. En este caso, debemos obtener al
final la siguiente lista: [1, 4, 7, 10]
'''

L = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
L1 = L[::3]
print(L1)
