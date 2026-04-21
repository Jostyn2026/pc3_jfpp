# Ejercicio 6 JFPP
# Condiciones en python


encendido = input("La computadora enciende? (si/no)")

pitidos = input("La computadora hace como pitidos al encender? (si/no) ")

monitor = input("EL monitor muestra la imagen? (si/no)")

if encendido == "no":
    print("\nFallo en conexion electrica")
else:
    print("\ntodo en orden al encender la maquina entonces ")
    if pitidos == "si":
        print("\nFallo en el hadware de la maquina")
    else:
        print("\nTodo en orden con la maquina")
        if monitor == "no":
            print("\nFallo en el monitor o la tarjeta grafica")
        else:
            print("\ntodo en orden con el monitor y cepu :)")

