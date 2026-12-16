def crear_criterio(anio_minimo, puntaje_minimo):
    def acepta(pelicula):
        _, anio, puntaje = pelicula
        return anio >= anio_minimo and puntaje >= puntaje_minimo

    return acepta


def crear_cartelera(acepta, presentar):
    def cartelera(peliculas):
        elegidas = filter(acepta, peliculas)
        ordenadas = sorted(elegidas, key=lambda p: p[2], reverse=True)
        return list(map(presentar, ordenadas))

    return cartelera
