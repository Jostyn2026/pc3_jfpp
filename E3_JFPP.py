# Ejercicio 3 JFPP
# Condiciones en python


monto = float(input("Igresa el mpnto a pagar: "))

if monto >= 500 :
    print("Su total a pagar es: " ,monto - (monto * 0.20))
    print("Se le aplico el 20%. :)")
elif monto >= 300:
    print("Su total a pagar es: ", monto-(monto * 0.15))
    print("Se le aplico el 15%. :]")
elif monto >= 100:
    print("Su total a pagar es: ", monto-(monto * 0.10))
    print("Se le aplico el 10%.")
else:
    print("Su total a pagar es: ", monto)
    print("Su compra no aplica descuento")
