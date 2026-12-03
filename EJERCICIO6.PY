name = input("Ingrese aqui su nombre:")
key = input("Ingrese aqui su contraseña:")
role = input("¿Cual es su rol?:")

nombre_correcto = "Cesar"
clave_correcta = "123456"

rol1 = "admin"
rol2 = "editor"
rol3 = "viewer"

estado_cuenta= True


if name == nombre_correcto:
    print("Usuario correcto, su usuario es:", name)

    if key == clave_correcta:
        print("Contraseña correcta, su contraseña es:", key)

        if estado_cuenta == True:
            print("Su cuenta esta activa")

            if role == rol1:
                print("Permisos como administrador")

            elif role == rol2:
                print("Permisos como editor")

            elif role == rol3:
                print("Permiso de solo vista previa")

            else:
                print("Rol invalido")
        
        else:
            print("Cuneta descativada, contactese con soporte")

    else:
        print("Contraseña incorrecta, intente nuevamente")

else:
    print("Usuario incorrecto, intente nuevamente")