import registrar_gasto
import listar_gastos

def menu():
    print("="*50)
    print("\tMI BOLSILLO\tFONDO DE EMPLEADOS UNIDOS")
    print("="*50)
    print("""
        1. Registrar gasto
        2. Listar gastos
        3. Ver total gastado
        4. Salir""")
    print("="*50)

def main():
    lista_gastos = []

    while True:
        menu()

        try:
            opcion = int(input("Ingrese opción: "))
        except ValueError:
            print("\n[Error] Por favor, ingrese un número válido del 1 al 4.\n")
            continue

        match opcion:
            case 1:
                nuevos = registrar_gasto.registrar_gasto()
                for g in nuevos:
                    lista_gastos.append(g)
                print("Gasto(s) guardado(s) correctamente en el sistema.\n")

            case 2:
                listar_gastos.listar_gastos(lista_gastos)

            case 3:
                listar_gastos.ver_total(lista_gastos)

            case 4:
                print("\n¡Gracias por usar MiBolsillo! Saliendo del programa...")
                break

            case _:
                print("\n[Error] Opción no válida. Elija un número entre 1 y 4.\n")

if __name__ == "__main__":
    main()