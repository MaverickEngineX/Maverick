username= input("Cual es su nombre de usuario:")
password= input("Cual es su contraseña: ")

correct_username="admin"
correct_password="python123"
active_account= True


if username != correct_username:
    print("Usuario incorrecto")

elif password!= correct_password:
      print("Contraseña incorrecta")

elif active_account == False:
     print("Cuenta bloqueada")

else:
     print("Logeo exitoso")