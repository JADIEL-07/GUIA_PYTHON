mis_amigos = []
for i in range(0, 3):
    amigos = input(f"Ingrese el nombre del amigo {i+1}: ")
    mis_amigos.append(amigos)

print(f"Mis amigos son: {mis_amigos}")

for amigo in mis_amigos:
    print(f"Hola {amigo}")
