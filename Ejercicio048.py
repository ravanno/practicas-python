'''
EJERCICIO 48: Concatenación de listas
Escribe una función concatListas(L1,L2,L3) que tome tres listas L1, L2 y L3 con parámetros y devuelva la concatenación
de estas tres listas.

Pruebas de verificación:
>> concatListas([0,9,8],[2,6,9],[True,False,"abc"])
[0,9,8,2,6,9,True,False,"abc"]

>> concatListas([[38,-1],3,-9],["xy","Francia"],[])
[[38,-1],3,-9,"xy","Francia"]
'''

def concatListas(L1,L2,L3):
    L1.extend(L2)
    L1.extend(L3)

    return L1

print(concatListas([0,9,8],[2,6,9],[True,False,"abc"]))
print(concatListas([[38,-1],3,-9],["xy","Francia"],[]))