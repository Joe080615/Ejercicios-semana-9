# Ejercicio 3: Cuantas letras tiene la frase del usuario
frase = input("Ingrese una frase: ")
frase_sin_espacios = frase.replace(" ", "")
cantidad_letras = len(frase_sin_espacios)
print("La cantidad de letras en la frase es:", cantidad_letras)
