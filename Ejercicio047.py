'''
EJERCICIO 47: Control de mayúsculas
Escriba una función ControlMay(frase) que tome una frase como parámetro y compruebe si dicha frase contiene al menos
una letra mayúscula. Si es así, la función debe devolver True en caso contrario False.

Pruebas de verificación:
>> ControlMay("Las verduras son buenas para la salud")
True

>> ControlMay("estoy aprendiendo el lenguaje python")
False
'''

def ControlMay(frase):
    resultado = False
    for c in frase:
        if c.isupper():
            resultado = True

    return resultado

print(ControlMay("Las verduras son buenas para la salud"))
print(ControlMay("estoy aprendiendo el lenguaje python"))