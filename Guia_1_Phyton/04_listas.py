#1 creacion de una lista: se utilizan corchetes [] y se separan por comas
inventario_frutas = ["Manzana", "Pera", "Mango", "Banano"]

#2 accediendo a un elemento especifico: Los programadores empezamos a contar desde cero!
print(f"La primera fruta del inventario es: {inventario_frutas[0]}") 
#Imprime manzana 

#3 la verdadera magia: combinando listas y el ciclo FOR
# por cada fruta individual dentro de la lista haz lo siguiente 

for fruta in inventario_frutas:
    print(f" ({fruta}) disponible en bodega")