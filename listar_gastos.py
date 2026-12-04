def listar_gastos(gastos):
    print("\n========== LISTA DE GASTOS ==========")

    if not gastos:
        print("No hay gastos registrados.")
    else:
        for gasto in gastos:
            print("-----------------------------------")
            print("Descripción:", gasto["Descripción"])
            print("Categoría:", gasto["Categoría"])
            print("Valor:", gasto["Valor"])

    print("===================================")