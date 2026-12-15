def resumen_puntajes(puntajes):
    minimo = min(puntajes)
    maximo = max(puntajes)
    promedio = round(sum(puntajes) / len(puntajes), 2)
    return (minimo, maximo, promedio)


def intercambiar_extremos(secuencia):
    if len(secuencia) < 2:
        return tuple(secuencia)
    primero, *medio, ultimo = secuencia
    return (ultimo, *medio, primero)


def distancia_manhattan(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)
