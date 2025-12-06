'''
EJERCICIO 27
Escribir un programa que permita recuperar la extensión de un archivo.
'''

import os

extension = os.path.basename(__file__).split('.')[1]
print(extension)