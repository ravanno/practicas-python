'''
EJERCICIO 29
Escriba un programa que permita mezclar aleatoriamente los elementos de una lista L.
Tomemos por ejemplo la lista L = [3, 6, 8, 7, 2, 's', 'ch', 'd']
'''
import random

L = [3, 6, 8, 7, 2, 's', 'ch', 'd']
random.shuffle(L)
print(L)