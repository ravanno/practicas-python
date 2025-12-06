'''
EJERCICIO 9: Números impares incluidos en un intervalo
Escribir un programa en Python que permita imprimir sólo los números
impares entre 10 y 20.
Nota: es necesario crear dos versiones, una con el bucle for y la otra
con el bucle while.
'''

for n in range(10, 21):
    if n % 2 != 0:
        print(n)

n = 10
while n <= 20:
    if n % 2 != 0:
        print(n)

    n += 1
