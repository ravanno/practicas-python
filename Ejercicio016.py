'''
EJERCICIO 16: Ordenar una cadena de caracteres
Escriba las instrucciones que permitan ordenar una cadena de
caracteres en orden alfabético ascendente. Para probar, vamos a tomar
la cadena c = "francia".
El programa debe devolver "aacfinr".
'''

c = "francia"
lista = [i for i in c]
lista.sort()
c = "".join(lista)
print(c)
