# Ejercicio 10 JFPP
# Condiciones en python

#Nombre del empleado
nombre = input("Introduce tu nombre: ")
# Proyectos completados
proyectos = int(input("Cuantos proyectos completaste: "))

#Cursos completados
cursos = int(input("Cuantos cursos de formacion completaste este año: "))

#Ver reconocimiento
reconocimiento = input("¿Recibiste un reconocimiento oficial?si/no ").lower()

#Se evaluan requisitos
if proyectos >= 5 and cursos >= 3 and reconocimiento == "si":
    print (nombre, ",Felicidades Eres elegible para el bono maximo")
elif proyectos >= 3 and cursos >= 2:
    print (nombre, ", Eres elegible para un bono estandar.")
elif proyectos >= 1:
    print (nombre, ", Recibiras un bono de participacion.")

else:
    print("No clasificar para este año")
