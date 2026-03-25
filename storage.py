def guardar_incidencias_txt(incidencias, archivo):
    with open(archivo, "w", encoding="utf-8") as f:
        for inc in incidencias:
            f.write(inc.resumen() + "\n")