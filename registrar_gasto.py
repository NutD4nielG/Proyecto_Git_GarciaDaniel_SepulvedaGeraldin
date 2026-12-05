def registrar_gasto():
    gasto_lst = []
    while True:
        print("="*50)
        print("\t\tREGISTRAR GASTO")
        print("="*50)
        gastoDicc = {"Descripción": input("Descripción: "),
                    "Categoría": input("Categoría: "),
                    "Valor": input("Valor: ")
                    }
        gasto_lst.append(gastoDicc)
        while True:
            salida = input("Desea agregar otro gasto? \nY/N ").upper()
            y = "Y"
            n = "N"
            if y == salida:
                break
            elif n == salida:
                return gasto_lst
                break
            else:
                print("Valor introducido, no válido")

prueba = registrar_gasto()
