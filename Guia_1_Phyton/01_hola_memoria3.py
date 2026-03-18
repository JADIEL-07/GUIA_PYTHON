#A veces necesitamos saber exactamente QUÉ tipo de dato tiene una caja 
# Usamos la funcion type() para que Python nos revele el secreto

dato_desconocido = "100" # Atencion ! Es un numero, pero esta entre comillas. Es un dato de tipo texto.
print (f"El dato es : {dato_desconocido} y su tipo es: {type(dato_desconocido)}")

# Conversion (Casting): Transformando la caja de texto a numero (Integer)
dato_convertido = int(dato_desconocido)
print(f"Ahora el dato es: {dato_convertido} y su tipo es: {type(dato_convertido)}")

# Ahora si podemos hacer matematicas 
print(f"Suma matematica real : {dato_convertido + 50}")