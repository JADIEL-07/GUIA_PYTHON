print("--- Vamos a hallar el valor total de tus productos ---")
total = 0

for number in range (1,6):
    precio = int(input(f"Ingresa el valor de tu producto numero {number}: "))
    total = total + precio

print (f"El costo total es de: ${total}")