'''
EJERCICIO 26
Escribir un programa que permita eliminar un elemento de una lista.
Consideremos la lista L = [1, 2, 3, 4, 5] y queremos eliminar el número 1.
'''

l = [1, 2, 3, 4, 5]

print(l)
num = int(input('¿Qué numero quieres eliminar? '))
l.remove(num)
print(l)