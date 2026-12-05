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

while True:
    menu()
    opcion = int(input("Ingrese opción: "))
    match opcion:
        case 1:
            registrar_gasto.registrar_gasto()
