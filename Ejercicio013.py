'''
EJERCICIO 13: Número de ocurrencias de un elemento
Escribir las instrucciones que permiten crear la lista L asignándole los
valores [3, 2, 2, 1, 9, 1, 2, 3, 7], luego calcular el número de apariciones
del número 1 en la lista L.
'''

L = [3, 2, 2, 1, 9, 1, 2, 3, 7]
unos = [n for n in L if n == 1]
print(len(unos))

print(L.count(1))
