# Ejercicio 7 JFPP
# Condiciones en python



anios_experiencia = int(input("Introduce tus anios de experiencia:"))

tecnologia = input("¿Prefieres trabajar en (backend/frontend/fullstack)? ").lower()

if anios_experiencia >= 5:
    senior = True
else:
    senior = False

if tecnologia == "backend" and senior:
    print(" Microservicios para banca digital.")
elif tecnologia == "frontend" and senior:
    print(" Plataforma de ventas en tiempo real.")
elif tecnologia == "fullstack" and senior:
    print (" ERP COMPLETO")
elif tecnologia == "backend" and not senior:
    print(" APIs básicas para e-commerce.")
elif tecnologia == "frontend" and not senior:
    print("Diseño de landing pages")
elif tecnologia == "fullstack" and not senior:
    print(" Módulo de autenticación de usuarios. ")
else:
    print("Error Tecnologia ingresada no reconocida.")
