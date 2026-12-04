
import main

def registrar_gasto():
    while True:
        main.menu()
        opcion = int(input("Ingrese opción: "))
        match opcion:
            case 1:
                while True:
                    print("="*50)
                    print("\t\tREGISTRAR GASTO")
                    print("="*50)
                    gastoDicc = {"Descripción": input("Descripción: "),
                                "Categoría": input("Categoría: "),
                                "Valor": input("Valor: ")
                                }
                    salida = input("Desea agregar otro gasto? \nY/N ").upper()
                    y = "Y"
                    n = "N"
                    if y == salida:
                        continue
                    elif n == salida:
                        return gastoDicc
                        break

prueba = registrar_gasto()
