# 1. Entrada de datos : El programa se pausa y espera a que el usuario escriba algo
# Nota: input() siempre guarda texto. Si queremos numeros lo envolvemos con int()

edad_usuario = int(input("Por favor ingresa tu edad en numeros: "))

# 2. Evaluacion logica: El programa analiza el dato ingresado
print("Evaluando permisos de acceso...")

# 3. Bifurcacion (If / Elif / Else): El codigo toma un solo camino
if edad_usuario >= 18:
    # Si la condicion es verdadera, entra a este bloque (nota el espacio a la izquierda)
    print("Acceso concedido: Eres mayor de edad")

elif edad_usuario >= 13:
    # Si la de arriba fue falsa, pero esta verdadera, entra aqui (Cortocircuito)
    print("Acceso restringido: Eres adolescente, necsitas permiso de un tutor")

else : 
    # Si ninguna de las anteriores fue verdadera, por descarte entra aqui
    print("Acceso denegado: Eres menor de edad")

# 4 Esta linea no tiene espacios a la izquierda, asi que se ejecuta siempre
print("Gracias por usar nuestro sistema")