# Ejercicio 8 JFPP
# Condiciones en python
#EVALUADOR DE SEGURIDAD DE CONTRASEÑAS

contraseña = input("Introduce una contraseña: ")

#Tamaño de la contraseña
longitud = len (contraseña)

#La contraseña tiene numeros
contiene_numeros = any(char.isdigit() for char in contraseña)

#La contraseña tiene mayusculas
contiene_mayusculas = any(char.isupper() for char in contraseña)

if longitud >= 12 and contiene_numeros and contiene_mayusculas:
    print("Contraseña fuerte")
elif longitud >= 8 and (contiene_numeros or contiene_mayusculas):
    print("Contraseña moderada")
else:
    print("Contraseña débil. Cambiar inmediatamente.")


print("Longitud de la contraseña:", longitud)
print("Contiene numeros? :", contiene_numeros)
print("Contiene mayusculas? :", contiene_mayusculas)
