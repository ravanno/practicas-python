'''
EJERCICIO 42: Creación de motivos
Escribe un programa que muestre la siguiente pirámide de estrellas:
*
**
****
******
********
**********
'''

'''
for i in (range(7)):
    if (i == 1):
        print("*")
    else:
        for j in (range((i-1)*2)):
            print("*", end="")
        print()
'''

for i in range(1, 11):
    if i % 2 == 0 or i == 1:
        print("*"*i)