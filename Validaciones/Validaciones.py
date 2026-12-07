import re
from datetime import datetime


def validar_ruc(ruc: str) -> bool:
    """Valida que el RUC tenga 11 dígitos numéricos y comience con 10 o 20."""
    ruc = str(ruc).strip()
    if not ruc.isdigit() or len(ruc) != 11:
        raise ValueError("El RUC debe contener exactamente 11 dígitos numéricos.")
    if not ruc.startswith(("10", "20")):
        raise ValueError("El RUC debe iniciar con '10' o '20'.")
    return True


def validar_correo(correo: str) -> bool:
    """Valida el formato básico de un correo electrónico."""
    patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(patron, str(correo).strip()):
        raise ValueError("El formato del correo electrónico no es válido.")
    return True


def validar_telefono(telefono: str) -> bool:
    """Valida que el teléfono tenga 9 dígitos numéricos."""
    telefono = str(telefono).strip()
    if not telefono.isdigit() or len(telefono) != 9:
        raise ValueError("El teléfono debe tener 9 dígitos numéricos.")
    return True


def validar_fecha_vigente(fecha_vencimiento: str) -> bool:
    """
    Verifica que una fecha en formato YYYY-MM-DD sea igual o posterior a hoy.
    Útil para validar vigencia de SCTR o documentación del proveedor.
    """
    try:
        fecha = datetime.strptime(fecha_vencimiento.strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("La fecha debe tener el formato YYYY-MM-DD.")

    if fecha < datetime.now().date():
        raise ValueError("El documento o seguro del proveedor se encuentra vencido.")
    return True
