'''
EJERCICIO 58: Número de apariciones en una lista
Escribe una función numeroOcurrencias(L) que tome como parámetro una lista L y devuelva una lista de tuplas donde
cada tupla corresponde a un elemento de la lista L con su número de ocurrencias en la lista.

Pruebas de verificación:
>> numeroOcurrencias([-4,8,-3,2,1,2,7,9,-3,8,1])
[(-4,1),(8,2),(-3,2),(2,2),(1,2),(7,1),(9,1)]

>> numeroOcurrencias(["a",3,4,"b","a",3])
[("a",2),(3,2),(4,1),("b",1)]
'''

def numeroOcurrencias(L):
    res = []

    for i in L:
        ct = L.count(i)
        tupla = (i,ct)
        if tupla not in res:
            res.append(tupla)

    return res

print(numeroOcurrencias([-4,8,-3,2,1,2,7,9,-3,8,1]))
print(numeroOcurrencias(["a",3,4,"b","a",3]))