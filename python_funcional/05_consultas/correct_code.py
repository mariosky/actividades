def seleccionar(peliculas, acepta):
    return list(filter(acepta, peliculas))


def consultar(peliculas, acepta, extraer):
    return list(map(extraer, seleccionar(peliculas, acepta)))
