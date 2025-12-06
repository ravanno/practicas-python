'''
EJERCICIO 18: Ordenar una lista de tuplas
Escriba un programa que permita ordenar una lista de tuplas L en orden
ascendente, basándose en el segundo elemento de la tupla.
La lista que consideraremos en este ejercicio es:
L = [("Manzana", 15), ("Banana", 8), ("Fresa", 12), ("Kiwi", 9), ("Melocotón", 2)]
La lista L que debemos tener al final del programa (después de ordenar):
L = [("Melocotón", 2), ("Banana", 8), ("Kiwi", 9), ("Fresa", 12), ("Manzana", 15)]
'''

L = [("Manzana", 15), ("Banana", 8), ("Fresa", 12), ("Kiwi", 9), ("Melocotón", 2)]
orden = []
for elemento, numero in L:
    orden.append(numero)

orden.sort()

L_ordenado = []
for o in orden:
    for elemento, numero in L:
        if o == numero:
            L_ordenado.append((elemento, numero))
            break


print(L)
print(L_ordenado)

# NOTA: Hay una mejor solución con función lambda y sort, pero todavía no he tenido esa lección
