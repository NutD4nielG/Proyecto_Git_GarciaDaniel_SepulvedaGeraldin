
import main

def registrar_gasto():
    while True:
        opcion = main.menu()
        match opcion:
            case 1:
                while True:
                    print("="*50)
                    print("REGISTRAR GASTO")
                    print("="*50)
                    gastoDicc = {"Descripción": input("Descripción: "),
                                "Categoría": input("Categoría: "),
                                "Valor": input("Valor: "),
                                "Salida": input("Dese agregar otro gasto? \nY/N ")}
                    if salida == Y:
                        break
                        return gastoDicc
                    else:
                        continue

