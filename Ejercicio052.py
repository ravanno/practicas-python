'''
EJERCICIO 52: Divisores y múltiplos
Escribir una función llamada divisoresMult(n,a,numUmbral) que permita encontrar los números desde 0 hasta un numUmbral
dado) que son divisibles por n y que no son múltiplos de a.

Pruebas de verificación:
>> divisoresMult(5,2,100)
[5,15,25,35,45,55,65,75,85,95]

>> divisoresMult(11,3,85)
[11,22,44,55,77]
'''

def divisoresMult(n,a,numUmbral):
    res = []
    for i in range(0, numUmbral+1):
        if i % n == 0 and i % a != 0:
            res.append(i)

    return res

print(divisoresMult(5,2,100))
print(divisoresMult(11,3,85))