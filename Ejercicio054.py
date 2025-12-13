'''
EJERCICIO 54: Eliminar espacios en una frase
Escribir una función llamada eliminarEsp(frase) que tome como parámetro una frase en forma de cadena de caracteres
y devuelve esa misma frase sin los espacios (si los hay) entre palabras.

Pruebas de verificación:
>> eliminarEsp("Francia es hermosa.")
Franciaeshermosa.

>> eliminarEsp("Me llevaré mi bicicleta.")
Mellevarémibicicleta.
'''

def eliminarEsp(frase):
    sin_espacios = ""
    for letra in frase:
        if letra != " ":
            sin_espacios += letra
    return sin_espacios

print(eliminarEsp("Francia es hermosa."))
print(eliminarEsp("Me llevaré mi bicicleta."))