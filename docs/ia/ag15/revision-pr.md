# AG-15 · Revisión del PR de la IA

## Hallazgos

| N.º | Línea(s) | Defecto | Riesgo | Compuerta o revisión que lo detecta |
|---:|---|---|---|---|
| 1 | `reembolso_v0.py:6-8` | Importa `reembolsos_peru`, dependencia ajena a la lista aprobada, y oculta su ausencia con una alternativa silenciosa. | Dependencia no revisada y resultados distintos según el entorno. | 6. Dependencias aprobadas. |
| 2 | `reembolso_v0.py:14-15` | Usa `horas_antes > 72`; la regla exige reembolso completo también con 72 h exactas. | Reembolso parcial incorrecto en el límite de 72 h. | 1. Pruebas de la spec. |
| 3 | `reembolso_v0.py:20` | Convierte dinero a `float` y usa `round` (mitad al par), no redondeo decimal de mitad hacia arriba. | Errores monetarios, por ejemplo S/ 60.125 debe resultar S/ 60.13. | 1. Pruebas de la spec; revisión humana de tipo monetario. |
| 4 | `reembolso_v0.py:21` | Codifica el límite de supervisor como 500, en vez de usar `politica.LIMITE_AGENTE` (S/ 300). | Derivaciones incorrectas y política duplicada. | 1. Pruebas de la spec y 7. Regla de la política. |
| 5 | `reembolso_v0.py:11-20` | No valida monto, horas ni motivo. | Acepta entradas inválidas y puede producir decisiones de negocio incorrectas. | 1. Pruebas de la spec. |
| 6 | `reembolso_v0.py:11,22-23` | Añade envío de correo no pedido y ejecuta `mail` con entrada interpolada en `shell=True`. | Efecto secundario no autorizado e inyección de comandos. | 3. Ruff (S602) y 4. Bandit (B602) detectan el shell; la revisión humana identifica que el correo no pertenece a la historia. |
| 7 | `tests_ia/test_reembolso_ia.py:9-10` | La prueba dice “reembolso medio” pero usa 72 horas y espera 50 %, perpetuando el error de frontera del código. | Las pruebas del PR pasan aunque contradigan la especificación. | Revisión humana comparando las pruebas con la spec; ninguna compuerta estática lo descubre. |

## Decisión

**Solicitar cambios.** No se debe fusionar el PR. Primero, eliminar el envío de correo y el uso de `shell=True`; validar todos los argumentos; corregir el límite de 72 horas; calcular dinero con `Decimal` y redondeo `ROUND_HALF_UP`; y comparar el reembolso con `politica.LIMITE_AGENTE`. También debe retirarse la dependencia no aprobada y reescribirse la prueba de 72 horas conforme a la especificación, añadiendo casos de frontera, validación y límite de supervisor.

Las tres pruebas incluidas no bastan: se originan en el mismo código y una confirma explícitamente su error de frontera. Que pasen solo demuestra consistencia con esas expectativas, no cumplimiento de HU-RC-21. Además, las compuertas automáticas no juzgan si el correo es comportamiento no solicitado ni si una prueba expresa correctamente la intención del negocio; eso requiere revisión humana.

## Comparación con la revisión asistida por IA

No se ejecutó una segunda revisión con un asistente externo en esta entrega. Por tanto, no hay hallazgos, falsos positivos u omisiones comparables que atribuirle; los siete hallazgos anteriores provienen de comparar el PDF, el borrador y sus pruebas.
