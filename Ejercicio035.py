'''
EJERCICIO 35: Presencia de un elemento en una lista
Escribe una función llamada VerifPresencia(a,L) que toma como parámetros una lista L y un elemento a.
La función devuelve True si el elemento existe en la lista L y False si el elemento no existe en la lista L.

Pruebas de verificación:
>> VerifPresencia(2,[1,2,3,4,5,6])
True

>> VerifPresencia(-1, [3,6,9,7,"abcr"])
False
'''

def VerifPresencia(a,L):
    if a in L:
        return True
    else:
        return False

print(VerifPresencia(2,[1,2,3,4,5,6]))
print(VerifPresencia(-1,[3,6,9,7,"abcr"]))