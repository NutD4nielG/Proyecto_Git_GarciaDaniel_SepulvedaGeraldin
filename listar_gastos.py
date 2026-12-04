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

def ver_total(gastos):
    total = 0

    for gasto in gastos:
        total += float(gasto["Valor"])

    print("\n========== TOTAL DE GASTOS ==========")
    print("El total de los gastos es: $", total)
    print("=====================================")