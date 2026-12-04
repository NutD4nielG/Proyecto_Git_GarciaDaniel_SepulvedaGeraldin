import registrar_gasto
from listar_gastos import listar_gastos, ver_total

def menu():
    print("="*50)
    print("\tMI BOLSILLO\tFONDO DE EMPLEADOS UNIDOS")
    print("="*50)
    print("""
    \t\t1.Registrar gasto
    \t\t2.Listar gastos
    \t\t3.Ver total gastado
    \t\t4.Salir""")
    gastos = []

def ejecutar_programa():
    gastos = []

    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nuevo_gasto = registrar_gasto()
            if nuevo_gasto:
                gastos.append(nuevo_gasto)

        elif opcion == "2":
            listar_gastos(gastos)

        elif opcion == "3":
            ver_total(gastos)

        elif opcion == "4":
            print("Gracias por utilizar Mi Bolsillo")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


ejecutar_programa()