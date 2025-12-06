'''
EJERCICIO 5
Crear una serie de instrucciones en Python que permitan declarar una
variable "var" y asignarle el valor "Hola". Luego, el programa debe
verificar si la varible "var" es un entero o una cadena de caracteres. Si
es un entero, el programa debe imprimir en la consola "Entero", y si es
una cadena de caracteres, el programa imprimirá "Cadena de caracteres"
en la consola.
'''

var = "Hola"

if isinstance(var, int):
    print("Entero")

if isinstance(var, str):
    print("Cadena de caracteres")
