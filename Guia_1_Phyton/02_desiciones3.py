# A veces necesitamos tomar unsa desicion DENTRO de otra desicion 
print("---Diagnostico de red---")
hay_internet = input("El modem tiene luces encendidas? (si/no): ")

if hay_internet == "si":
    print("Paso 1: El equipo recibe energia")

    # Este if esta DENTRO del if principal. solo se evalua si el primero fue "si"
    luz_roja = input ("Alguna de las luces es color rojo? (si/no): ")
    if luz_roja == "si":
        print("Fallo detectado: Problema en la fibra optica. Llama a soporte")
    else:
        print("Todo normal: Su conexion esta operando al 100%")

else:
    print("Fallo critico: Verifique que el equipo este conectado a la corriente")
    
    
