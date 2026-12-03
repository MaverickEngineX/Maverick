#SISTEMA DE ACCESO CON CONDICIONALES ANIDADAS

nombre = input("¿Cual es su nombre?: ")
key = input("¿Cual es su contraseña:")
estado_cuenta = True

name= "Daniel"
contraaseña= "12345"


if nombre == name:
    print("Su usuario es:", nombre)
    
    if key == contraaseña:
        print("Su contraseña es:", key)

        if estado_cuenta == True:
            print("Estado de la cuenta activa")
            
        else:
            print("Cuenta desactivada")


    else:
        print("Contraseña incorrecta")

else:
    print("Usuario incorrecto")
