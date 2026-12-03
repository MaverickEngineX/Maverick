username= input("Escriba aqui su nombre:")
role= input("Que rol poseé:")
print("Su nombre es:", username)

#ROLES USUARIOS
r1 = "Admin"
r2 = "Editor"
r3 = "Viewer"
estado_cuenta = True

if username=="":
    print("Username required")

elif estado_cuenta == False:
    print("Cuenta bloqueada")

elif r1 == role:
    print("Acceso completo")

elif r2 == role:
    print("Acceso como editor")

elif r3 == role:
    print("Solo vista")

else:
    print("Rol invalido")