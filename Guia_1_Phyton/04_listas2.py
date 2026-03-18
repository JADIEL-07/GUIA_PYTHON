carrito_compras = ["Leche", "Huevos", "Pan"]
print (f"Carrito inicial: {carrito_compras}")

#1 agregar al final (.append)
carrito_compras.append("Cafe")
print(f"Agregue cafe: {carrito_compras}")

#2 agregar al final (.remove)
carrito_compras.remove("Leche")
print(f"Quite la leche : {carrito_compras}")

#3 cambiar un elemento sabiendo su posicion cajon [0]
carrito_compras[0] = "Huevos campesinos"
print(f"cambie los huevos normales: {carrito_compras}")