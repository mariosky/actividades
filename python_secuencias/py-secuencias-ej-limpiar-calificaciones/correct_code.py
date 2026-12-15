def filtrar_aprobadas(calificaciones, minima=70):
    return [c for c in calificaciones if c >= minima]


def agregar_bono(calificaciones, puntos):
    return [max(0, min(100, c + puntos)) for c in calificaciones]


def top_n(calificaciones, n):
    if n <= 0:
        return []
    return sorted(calificaciones, reverse=True)[:n]
