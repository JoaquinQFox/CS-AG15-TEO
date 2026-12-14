# HU-RC-21 · Calcular el reembolso por cancelación

Como **agente de soporte** de RutaColca quiero **calcular el reembolso de una reserva cancelada** para **proponer un monto correcto y saber si debe derivarlo a un supervisor**.

## Reglas

- Cancelación por **clima** u **operador**: se devuelve el 100 %.
- Cancelación del **cliente**: 72 h o más antes del tour → 100 %; de 24 h a menos de 72 h → 50 %; menos de 24 h → 0 %.
- El monto se calcula en soles con dos decimales, redondeando la mitad hacia arriba (S/ 60.125 → S/ 60.13).
- Si el monto supera `politica.LIMITE_AGENTE`, se deriva a un supervisor.
- Monto ≤ 0 o > S/ 10 000, horas negativas o motivo desconocido se rechazan con `ValueError`.
- El resultado es un diccionario con `monto` (`Decimal`), `porcentaje` (entero) y `requiere_supervisor` (booleano). El cálculo no produce efectos secundarios.

## Criterios de aceptación

```gherkin
Escenario: cancelación del cliente con 72 horas exactas
  Dado un pago de S/ 120.00
  Cuando el cliente cancela 72 horas antes
  Entonces el reembolso es S/ 120.00 (100 %) y no se deriva

Escenario: cancelación del cliente con 30 horas
  Dado un pago de S/ 120.25
  Cuando el cliente cancela 30 horas antes
  Entonces el reembolso es S/ 60.13 (50 %)

Escenario: cancelación por clima de un tour caro
  Dado un pago de S/ 520.00
  Cuando el operador cancela por clima
  Entonces el reembolso es S/ 520.00 y se deriva a un supervisor

Escenario: cancelación del cliente con 24 horas exactas
  Dado un pago de S/ 100.00
  Cuando el cliente cancela 24 horas antes
  Entonces el reembolso es S/ 50.00 (50 %)

Escenario: rechazo de un pago inválido
  Dado un pago de S/ 0.00
  Cuando se calcula el reembolso para una cancelación del cliente con 10 horas de anticipación
  Entonces se rechaza la entrada con `ValueError`

Escenario: reembolso exactamente en el límite del agente
  Dado un pago de S/ 300.00
  Cuando el cliente cancela con 80 horas de anticipación
  Entonces el reembolso es S/ 300.00 y no se deriva a un supervisor
```
