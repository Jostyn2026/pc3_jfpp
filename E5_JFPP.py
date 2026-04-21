# Ejercicio 4 JFPP
# Condiciones en python

# Solicitamos la opcion elejida
print("Opcion 1:Cafe")
print("Opcion 1:Te")
print("Opcion 1:Chcolate caliente")
opcion = int(input("Elije la opcion que deseas selecionar: "))

if opcion == 1:
    print("\nHas elejido un delicioso cafe")
elif opcion == 2:
    print("\nHas elejido un delicioso Te")
elif opcion == 3:
    print("\nHas elejido un delicioso chocolate caliente")
elif opcion >= 4:
    print( "\nopcion no valida, no se encuentra en nuestro menu")