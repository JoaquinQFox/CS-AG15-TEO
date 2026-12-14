"""Cálculo puro del reembolso de una reserva cancelada."""
from decimal import Decimal, ROUND_HALF_UP

from rutacolca import politica


_CENTAVO = Decimal("0.01")
_MONTO_MAXIMO = Decimal("10000")
_HRS_REEMBOLSO_COMPLETO = 72
_HRS_REEMBOLSO_PARCIAL = 24


def calcular_reembolso(monto_pagado, horas_antes, motivo):
    """Devuelve el monto, porcentaje y si se requiere derivar a supervisor."""
    monto = Decimal(str(monto_pagado))
    if not Decimal("0") < monto <= _MONTO_MAXIMO:
        raise ValueError("monto_pagado debe ser mayor que 0 y no superar 10000")
    if horas_antes < 0:
        raise ValueError("horas_antes debe ser un número no negativo")
    if motivo not in politica.MOTIVOS:
        raise ValueError("motivo desconocido")

    if motivo in ("clima", "operador") or horas_antes >= _HRS_REEMBOLSO_COMPLETO:
        porcentaje = 100
    elif horas_antes >= _HRS_REEMBOLSO_PARCIAL:
        porcentaje = 50
    else:
        porcentaje = 0

    reembolso = (monto * porcentaje / 100).quantize(_CENTAVO, rounding=ROUND_HALF_UP)
    return {
        "monto": reembolso,
        "porcentaje": porcentaje,
        "requiere_supervisor": reembolso > politica.LIMITE_AGENTE,
    }
