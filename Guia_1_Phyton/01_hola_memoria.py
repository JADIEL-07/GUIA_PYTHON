# 1. Salida estatica: El programa "habla" mostrando texto en pantalla
print("Iniciando el sistema de diagnostico...")

#2. Asignacio de estado: Guardando valores en la memoria (creando "cajas")
temperatura_cpu = 45        # Guardamos un numero entero (Integer)
voltaje = 1.2               # Guardamos un numero decimal (Float) 
estado_sistema = "Estable"  # Guardamos texto (String - siempre entre comillas)

#3. Recuperacion e interpolacion (La letra 'f' antes de las comillas permite meter variables dentro de un texto fácilmente.) 
print (f"Estado actual : {estado_sistema}")
print (f"Lecturas : {temperatura_cpu} C a {voltaje} V" )

#4. El flujo termina cuando no hay mas lineas de codigo 
print("Diagnostico finalizado.")

