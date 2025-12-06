'''
EJERCICIO 28
Escriba un programa que permita calcular el tiempo de ejecución de un script.
Tomemos como ejemplo el script del ejercicio 24 y calculemos el tiempo de ejecución.
El programa debe mostrar al final la tabla de multiplicación del ejercicio 24 junto con el tiempo de ejecución.
'''
import time

inicio = time.time()

numero = 8
for i in range(0, 11):
    print(f"{numero} x {i} = {numero * i}")

final = time.time()

print("Tiempo de ejecución del código:", (final - inicio))