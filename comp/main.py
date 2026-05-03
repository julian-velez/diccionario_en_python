# titulo video Cómo crear un diccionario en Python paso a paso


# Creamos un diccionario vacío llamado "dobles"
dobles = {}

# Iniciamos un bucle que va desde 0 hasta 9 (10 números en total)
for i in range(10):
    
    # En cada iteración:
    # - "i" es la clave del diccionario
    # - "i * 2" es el valor (el doble de i)
    # Ejemplo: si i = 3 → dobles[3] = 6
    dobles[i] = i * 2

# Al finalizar el bucle, imprimimos el diccionario completo
print(dobles)