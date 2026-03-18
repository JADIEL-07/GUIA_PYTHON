colores = ["Rojo", "Azul", "Verde"]
disgusto = input(f"De los siguientes colores: {colores} cual no te gusta? ")
colores.remove(disgusto)

print(f"Se ha quitado el color. {colores}")