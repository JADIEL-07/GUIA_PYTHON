concesionario = []
#Carga de datos
for i in range(3):
    print(f"Vehiculo {i+1}")

    marca = input("Ingresa la marca del vehiclo: ")
    modelo = int(input("ingresa el modelo del vehiculo: "))
    precio = int(input("Ingresa el precio del vehiculo: "))

    diccionario = {
        "marca": marca,
        "modelo": modelo,
        "precio": precio
    }
    concesionario.append(diccionario)

#Resultados
for i, vehiculos in enumerate(concesionario):
    print(f"Vehiculo numero {i+1} registrado: {concesionario[i]}")

#OTRA MANERA DE MOSTRAR SERIA ASI:

#cont = 0
#for vehiculos in concesionario:
    #cont = cont+1
    #print(f"Vehiculo numero {cont} registrado: {vehiculos}")

#ESTO SUCEDE PQ LA VARIABLE VEHICULOS TOMA EL VALOR DE DICCIONARIO
#Explicacion detallada: “Python Recorre la lista concesionario y en cada vuelta guarda un elemento de la lista en la variable(vehiculos)”