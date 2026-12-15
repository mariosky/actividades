def valor_total(inventario):
    return round(sum(cantidad * precio for _, cantidad, precio in inventario), 2)


def productos_agotados(inventario):
    return [nombre for nombre, cantidad, _ in inventario if cantidad == 0]


def actualizar_stock(inventario, nombre, delta):
    resultado = []
    for item_nombre, cantidad, precio in inventario:
        if item_nombre == nombre:
            resultado.append((item_nombre, max(0, cantidad + delta), precio))
        else:
            resultado.append((item_nombre, cantidad, precio))
    return resultado
