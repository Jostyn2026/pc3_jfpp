# Ejercicio 9 JFPP
# Condiciones en python
#VERIFICACION DE TICKET

area = input("En que area es el problema? (software/hardware/red): "). lower()
gravedad = input("Que tan grave es el problema? (alta/media/baja) : ") . lower()


if area == "software" and gravedad == "alta":
    print(" Prioridad critica Escalar a desarrolladores senior. ")
elif area == "software" and gravedad == "media":
    print(" Prioridad alta Resolver en menos de 24 horas.")
elif area == "hardware" and gravedad == "alta":
    print(" Prioridad critica Enviar equipo de reparacion")
elif area == "hardware" and gravedad == "media":
    print(" Prioridad alta Evaluación remota")
elif area == "red" and gravedad == "alta":
    print(" Prioridad critica Escalar a admins de red")
elif area == "red" and gravedad == "media":
    print(" Prioridad alta Diagnóstico inmediato.")
else:
    print(" Prioridad normal Programar revisión en 48 horas.")
