import registrar_gasto
# import listar_gastos  # Puedes usarlo si tienes la función separada en otro archivo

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
    # Lista donde se almacenarán todos los diccionarios de gastos
    lista_gastos = []

    while True:
        menu()
        
        # Validación para evitar que el programa falle si ingresan letras
        try:
            opcion = int(input("Ingrese opción: "))
        except ValueError:
            print("\n[Error] Por favor, ingrese un número válido del 1 al 4.\n")
            continue

        match opcion:
            case 1:
                # Registra el gasto y lo añade a la lista principal
                gasto = registrar_gasto.registrar_gasto()
                lista_gastos.append(gasto)
                print("Gasto guardado correctamente en el sistema.\n")

            case 2:
                print("\n" + "="*30)
                print("\tLISTA DE GASTOS")
                print("="*30)
                if not lista_gastos:
                    print("No hay gastos registrados todavía.")
                else:
                    for i, g in enumerate(lista_gastos, 1):
                        print(f"{i}. Descripción: {g['Descripción']} | Categoría: {g['Categoría']} | Valor: {g['Valor']}")
                print("="*30 + "\n")

            case 3:
                print("\n" + "="*30)
                print("\tTOTAL GASTADO")
                print("="*30)
                if not lista_gastos:
                    print("Total gastado: $0")
                else:
                    # Sumamos los valores convirtiéndolos a número (float/int)
                    total = sum(float(g['Valor']) for g in lista_gastos)
                    print(f"Gastos registrados: {len(lista_gastos)}")
                    print(f"Total gastado: ${total}")
                print("="*30 + "\n")

            case 4:
                print("\n¡Gracias por usar MiBolsillo! Saliendo del programa...")
                break

            case _:
                print("\n[Error] Opción no válida. Elija un número entre 1 y 4.\n")

if __name__ == "__main__":
    main()