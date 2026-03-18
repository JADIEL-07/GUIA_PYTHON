#1 Podemos meter diccionarios DENTRO de una lista. Asi funcionan las bases de Datos
estudiantes =[
    {"nombre": "Ana", "nota": 90},
    {"nombre": "Luis", "nota": 50}
]

#2 Evaluando a todos los estudiantes de forma automatica
for persona in estudiantes :
    if persona["nota"] >= 60:
        print(f"{persona['nombre']} ha aprobado")