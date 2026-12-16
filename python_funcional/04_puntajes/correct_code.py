def ajustar_puntaje(puntaje, cambio):
    return min(100, max(0, puntaje + cambio))


def ajustar_catalogo(peliculas, cambio):
    return [
        (titulo, anio, ajustar_puntaje(puntaje, cambio))
        for titulo, anio, puntaje in peliculas
    ]
