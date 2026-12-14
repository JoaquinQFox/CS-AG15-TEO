# AGENTS.md · RutaColca

## Proyecto
Plataforma de reservas de tours al valle del Colca. Python 3.12. Paquete `rutacolca/`.

## Cómo trabajar
1. Lee `specs/hu-rc-21/spec.md`, `rutacolca/politica.py` y las pruebas de `tests/` antes de cambiar código.
2. Escribe o actualiza primero las pruebas desde la especificación; después implementa el cambio mínimo.
3. Conserva la firma y el formato de salida acordados, y explica cualquier decisión de negocio.
4. Ejecuta las pruebas y las siete compuertas antes de proponer el cambio.
5. Haz un commit por tarea con el identificador de historia: `HU-RC-21: ...`.

## Compuertas obligatorias
- `python calidad/verificar.py rutacolca.reembolso` debe terminar con 7/7.

## Prohibido
- No agregues dependencias fuera de `calidad/dependencias_aprobadas.txt`.
- No uses `shell=True`, `eval`, `exec` ni ejecutes procesos, correo o red desde una función de cálculo.
- No copies límites o porcentajes de `rutacolca/politica.py`; importa y usa la política compartida.
- No uses `float` para dinero; usa `Decimal` y redondeo explícito de mitad hacia arriba.
- Valida todas las entradas conforme a la especificación y prueba cada límite exacto.
- No agregues comportamiento que la historia no solicite.
- No incluyas datos personales reales, claves ni tokens en código, pruebas o prompts.
