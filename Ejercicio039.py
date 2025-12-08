'''
EJERCICIO 39: Añadir elementos a un diccionario
Escribir una función llamada anadirElementoDicc(clave,valor,d) que toma 3 parámetros de entrada:
un diccionario d, una clave y un valor asociado. La función debe permitir agregar esta clave y su valor
al diccionario d. Por último, la función debe devolver el diccionario d que contiene la nueva clave.

Pruebas de verificación:
>> anadirElementoDicc("baptiste", 29, {"julien": 14, "laurent": 31})
{"julien: 14, "laurent": 31, "baptiste", 29}

>> anadirElementoDicc("peso", 65.3, {})
{"peso", 65.3}
'''

def anadirElementoDicc(clave,valor,d):
    d.update({clave:valor})

    return d

print(anadirElementoDicc("baptiste", 29, {"julien": 14, "laurent": 31}))
print(anadirElementoDicc("peso", 65.3, {}))