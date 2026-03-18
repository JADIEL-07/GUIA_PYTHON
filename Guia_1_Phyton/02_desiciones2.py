# 1. Pedimos dos datos diferentes al usuario
tiene_licencia = input("¿Tienes licencia de conducir? (si/no): ")
esta_sobrio = input("Has bebido alcohol hoy? (si/no): ")

# 2. Usamos 'and' (Y). Ambas condiciones deben ser verdaderas para entrar
if tiene_licencia == "si" and esta_sobrio == "no":
    print("Puedes conducir el vehículo")
else:
    print("Entregue las llaves. No puedes conducir")
