#1 Creacion de una tupla: a diferencia de las listas, se usan PARENTESIS ()
coordenadas_bogota = (4.7110, -74.0721)
meses_year = ("Enero", "Febrero", "Marzo")

#2 Se accede exactamnete igual que a una lista (empezando desde el cero)
print(f"La latitud de Bogota es: {coordenadas_bogota}")
print(f"El primer mes es: {meses_year}")

#3 LO QUE NO SE PUEDE HACER (INmutabilidad)
# Si intentas: coordenadas_bogota[0] = 5.0 -> ERROR CRITICO