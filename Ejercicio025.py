'''
EJERCICIO 25
Escribir un programa que muestre la carpeta en la que se encuentra el script de Python actual.
'''
import os

#ruta = path.dirname(path.abspath(__file__))
ruta = os.getcwd()

print(ruta)