#1 Creacion de un diccionario: Se usan llaves {} y el formato "Clave" : "Valor"
aprendiz = {
    "nombre": "Carlos",
    "edad": 25,
    "curso": "Programacion",
    "activo": True
}

#2 Accediendo a datos especificos usando la "Etiqueta" (Clave)
print(f"Nombre: {aprendiz["nombre"]}")


#3 Modificando un valor ya existente y agregando nuevos
aprendiz["edad"]= 26
aprendiz["ciudad"]= "Bogota" #Nueva clave (Python crea automaticamente la llave si no estaba creada)

print(f"{aprendiz}")