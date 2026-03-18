# El verdadero poder esta en combinar todo lo que hemos aprendido 

print("--- Filtro de seguridad ---")
edades_acceso=[15,22,17,30,14]

for edad in edades_acceso:
    #En cada vuelta, evaluamos a la persona actual
    if edad>= 18:
        print(f"Persona de {edad} years: Acceso permitido")
    else:
        print(f"Persona de {edad} years: Acceso bloqueado")