# Sistema de Gestión de Proveedores (`sistemamitsui-`)

Proyecto desarrollado en **Python** para gestionar el registro, control y validación de proveedores, asegurando el cumplimiento de sus datos y documentación vigente.

## Estructura del Repositorio

```text
sistemamitsui-/
├── Errores/
│   └── Errores.py                  # Excepciones personalizadas para el manejo de errores del sistema
├── Validaciones/
│   └── Validaciones.py             # Funciones de validación (RUC, correo, teléfono y vigencia de documentos/SCTR)
├── sistema_gestión_proveedores/    # Lógica principal del sistema de gestión de proveedores
└── README.md                       # Documentación general del proyecto

```

## Funcionalidades Principales

- **Validación de datos de proveedores (`Validaciones/Validaciones.py`):**
  - Verificación de RUC (11 dígitos numéricos iniciados en `10` o `20`).
  - Validación de formato de correo electrónico y número telefónico de 9 dígitos.
  - Control de vigencia de fechas (útil para verificación de SCTR y documentación obligatoria).
- **Manejo centralizado de errores (`Errores/Errores.py`):**
  - Separación de excepciones específicas para capturar fallos de ingreso o reglas de negocio.
- **Gestión de proveedores (`sistema_gestión_proveedores`):**
  - Módulo central con el flujo principal del sistema.

## Requisitos e Instalación

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/Josezamora28/sistemamitsui-.git
   cd sistemamitsui-
   ```
2. Asegurarse de tener instalado **Python 3.10** o superior.
3. Ejecutar el módulo principal desde la terminal o Visual Studio Code.

## Colaboradores

- [Josezamora28](https://github.com/Josezamora28)
- [fabianquispe12](https://github.com/fabianquispe12)
- [yossicf-maker](https://github.com/yossicf-maker)
