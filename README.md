# RutaColca

Plataforma de reservas de tours al valle del Colca. El proyecto requiere Python 3.12 y contiene el cálculo de reembolsos de la historia HU-RC-21.

## Preparar el entorno

Desde la raíz del proyecto, crea y activa un entorno virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

Instala las dependencias aprobadas por el equipo:

```bash
python -m pip install -r calidad/dependencias_aprobadas.txt
```

## Ejecutar las pruebas

Las pruebas de especificación están en `tests/` y se ejecutan con:

```bash
python -m pytest -q tests
```

Para medir la cobertura de `rutacolca.reembolso`:

```bash
python -m pytest -q tests --cov=rutacolca.reembolso --cov-report=term-missing
```

`tests_ia/` contiene pruebas del borrador generado por IA; no forma parte de las pruebas usadas por las compuertas de `rutacolca.reembolso`.

## Ejecutar las compuertas de calidad

Ejecuta el verificador desde la raíz del repositorio:

```bash
python calidad/verificar.py rutacolca.reembolso
```

El resultado esperado es `7/7 compuertas`. El verificador ejecuta las pruebas de `tests/`, comprueba cobertura mínima del 90 %, estilo y errores con Ruff, seguridad con Bandit, complejidad ciclomática con Radon, dependencias aprobadas y uso del límite compartido de la política.

## Estructura relevante

- `rutacolca/`: implementación y política compartida.
- `tests/`: pruebas de la especificación HU-RC-21.
- `tests_ia/`: pruebas del borrador de IA.
- `calidad/dependencias_aprobadas.txt`: dependencias autorizadas.
- `calidad/verificar.py`: siete compuertas de calidad.
- `specs/hu-rc-21/spec.md`: reglas y criterios de aceptación.
