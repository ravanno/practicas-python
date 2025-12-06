'''
EJERCICIO 17: Elementos en común entre dos listas
Escriba un programa que, dadas dos listas L1 y L2, devuelva una lista L3
que contenga los elementos en común entre L1 y L2.
Para probar, vamos a tomar las listas:
L1 = [9, 8, 7, 14, 3, 2, "a", "p", "hola", "b"]
L2 = ["b", 1, 9.2, 6, 3, 9, "p"]
'''

L1 = [9, 8, 7, 14, 3, 2, "a", "p", "hola", "b"]
L2 = ["b", 1, 9.2, 6, 3, 9, "p"]
L3 = [i for i in L1 if i in L2]
print(L3)
