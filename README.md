# Parcial 1 - Programación Avanzada

## Sistema base de incidencias

Este repositorio contiene el código base del parcial. El sistema actual funciona, pero debe ser reorganizado y mejorado de acuerdo con las instrucciones publicadas para la actividad.

## Contenido inicial

- `main.py`: sistema funcional base entregado al estudiante.
- `tests/test_incidencias.py`: pruebas automáticas base del parcial.

## Preparación del entorno

Crear entorno virtual:

```bash
python -m venv .venv
```

Activar entorno virtual:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución del sistema base

```bash
python main.py
```

## Ejecución de pruebas

```bash
pytest
```

o

```bash
python -m pytest
```

## Archivos esperados en la solución final

En la versión reorganizada del estudiante deben existir, como mínimo, los siguientes elementos:

- `main.py`
- `models.py`
- `storage.py`
- el módulo o archivo de control que decida utilizar de acuerdo con la estructura pedida en la guía
- `tests/`
- `README.md`

## Importante

Para la autoevaluación se deben respetar exactamente estos nombres:

- `Incidencia`
- `IncidenciaSoftware`
- `IncidenciaHardware`
- `guardar_incidencias_txt`
- `resumen`
