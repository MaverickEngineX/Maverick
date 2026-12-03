nota = int(input("Ingresa la nota que obtuviste: "))

if nota> 100 or nota < 0:
      print("Nota ivnalida")

elif nota<=49:
        print("Fallaste")

elif nota<=69:
    print("Regular")

elif nota<=89:
    print("Bien")

elif nota<=100:
    print("Sobresaliente")
