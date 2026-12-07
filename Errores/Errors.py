class SistemaError(Exception):
    def __init__(self, e_mensaje):
        self.mensaje = e_mensaje
        super().__init__(e_mensaje)


class DniInvalidoError(SistemaError):
    def __init__(self, e_dni):
        self.dni = e_dni
        super().__init__(f"DNI inválido: {e_dni}. Debe tener 8 dígitos numéricos.")


class RucInvalidoError(SistemaError):
    def __init__(self, e_ruc):
        self.ruc = e_ruc
        super().__init__(f"RUC inválido: {e_ruc}. Debe tener 11 dígitos numéricos.")


class CampoVacioError(SistemaError):
    def __init__(self, e_campo):
        self.campo = e_campo
        super().__init__(f"El campo '{e_campo}' es obligatorio.")


class FechaInvalidaError(SistemaError):
    def __init__(self, e_fecha):
        self.fecha = e_fecha
        super().__init__(f"Fecha inválida: {e_fecha}. Use el formato dd/mm/aaaa.")


class CondicionInvalidaError(SistemaError):
    def __init__(self, e_valor):
        self.valor = e_valor
        super().__init__(f"Condición inválida: {e_valor}. Solo se permite APTO o NO APTO.")


class ProveedorNoEncontradoError(SistemaError):
    def __init__(self, e_dni):
        self.dni = e_dni
        super().__init__(f"Proveedor no encontrado: {e_dni}.")


class ProveedorExistenteError(SistemaError):
    def __init__(self, e_dni):
        self.dni = e_dni
        super().__init__(f"Ya existe un proveedor registrado con el DNI {e_dni}.")


class SCTRExistenteError(SistemaError):
    def __init__(self, e_dni):
        self.dni = e_dni
        super().__init__(f"El proveedor {e_dni} ya tiene un SCTR registrado. Use la opción 6. Renovar SCTR.")


class SCTRNoRegistradoError(SistemaError):
    def __init__(self, e_dni):
        self.dni = e_dni
        super().__init__(f"El proveedor {e_dni} no tiene un SCTR registrado. Use la opción 2. Registrar SCTR.")


class IngresoNoPermitidoError(SistemaError):
    def __init__(self, e_motivo):
        self.motivo = e_motivo
        super().__init__(f"Ingreso no permitido: {e_motivo}")


class RangoFechasInvalidoError(SistemaError):
    def __init__(self, e_inicio, e_fin):
        self.inicio = e_inicio
        self.fin = e_fin
        super().__init__("Rango de fechas inválido: la fecha final es anterior a la fecha inicial.")


class PermisoDenegadoError(SistemaError):
    def __init__(self, e_usuario, e_opcion):
        self.usuario = e_usuario
        self.opcion = e_opcion
        super().__init__(f"El usuario {e_usuario} no tiene permiso para la opción {e_opcion}.")


class CredencialesInvalidasError(SistemaError):
    def __init__(self, e_usuario):
        self.usuario = e_usuario
        super().__init__("Usuario o clave incorrectos.")
