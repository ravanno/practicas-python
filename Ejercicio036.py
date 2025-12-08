'''
EJERCICIO 36: Calcular la suma de los números
Escribe un programa que calcule la suma de los dígitos de un numero.
El programa debe mostrar el resultado en la consola.

Algunos ejemplos:
- Para el número 149, el programa muestra 14
- Para el número 3018, el programa muestra 12
'''

#num = 149
num = 3018
sum = 0

L = list(str(num))
for i in L:
    sum += int(i)
print(sum)