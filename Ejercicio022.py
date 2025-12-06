'''
EJERCICIO 22: Utilización del método format()
Escribir un programa que permita truncar un número decimal a 2 cifras
después de la coma.
Por ejemplo, si tomamos el número decimal 187,632587, el programa
deberá mostrar 187,63.
'''

numero = 187.632586
numero = float(format(numero, '.2f'))
print(numero)
print(type(numero))
