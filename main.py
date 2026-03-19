"""Sistema base de incidencias para el Parcial 1 de Programación Avanzada."""

incidencias = []


def agregar_incidencia():
    """Solicita los datos de una incidencia y la agrega a la lista."""
    tipo = input("Tipo (software/hardware): ").strip().lower()
    codigo = input("Código: ").strip()
    usuario = input("Usuario: ").strip()
    descripcion = input("Descripción: ").strip()
    extra = input("Aplicación o dispositivo: ").strip()

    incidencia = {
        "tipo": tipo,
        "codigo": codigo,
        "usuario": usuario,
        "descripcion": descripcion,
        "extra": extra,
    }

    incidencias.append(incidencia)
    print("Incidencia registrada.")



def obtener_resumen(incidencia):
    """Retorna un resumen en texto de una incidencia."""
    if incidencia["tipo"] == "software":
        return (
            "[SOFTWARE] "
            + incidencia["codigo"]
            + " - "
            + incidencia["usuario"]
            + " - "
            + incidencia["extra"]
            + " - "
            + incidencia["descripcion"]
        )

    if incidencia["tipo"] == "hardware":
        return (
            "[HARDWARE] "
            + incidencia["codigo"]
            + " - "
            + incidencia["usuario"]
            + " - "
            + incidencia["extra"]
            + " - "
            + incidencia["descripcion"]
        )

    return (
        "[GENERAL] "
        + incidencia["codigo"]
        + " - "
        + incidencia["usuario"]
        + " - "
        + incidencia["descripcion"]
    )



def mostrar_incidencias():
    """Muestra todas las incidencias registradas."""
    if not incidencias:
        print("No hay incidencias registradas.")
        return

    for incidencia in incidencias:
        print(obtener_resumen(incidencia))



def guardar_incidencias():
    """Guarda las incidencias en un archivo de texto."""
    archivo = open("incidencias.txt", "w", encoding="utf-8")
    for incidencia in incidencias:
        archivo.write(obtener_resumen(incidencia) + "\n")
    archivo.close()
    print("Incidencias guardadas en incidencias.txt")



def main():
    """Ejecuta el menú principal del sistema."""
    while True:
        print("\n--- Sistema de incidencias ---")
        print("1. Agregar incidencia")
        print("2. Mostrar incidencias")
        print("3. Guardar incidencias")
        print("4. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            agregar_incidencia()
        elif opcion == "2":
            mostrar_incidencias()
        elif opcion == "3":
            guardar_incidencias()
        elif opcion == "4":
            print("Programa finalizado.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
