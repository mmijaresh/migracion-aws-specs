# Especificación Funcional - HU-MAS-080: Consola de Consulta y Filtrado Multicriterio de Líneas OPEX por Proveedor

## 1. Propósito y Objetivos de Negocio

El objetivo principal de esta Historia de Usuario es proporcionar a los analistas de Finanzas (GETEC) y a los gestores de Despliegue (Integratel) una consola web centralizada para el monitoreo, consulta y auditoría de las asignaciones de **Líneas de Gasto Operativo (OPEX) por Empresa Colaboradora** (módulo legacy `getMantLineaOpexProveedor`).

En el modelo de control financiero de Más Despliegue, todo desembolso corriente (mantenimiento, cuadrillas, suministros menores) requiere que el proveedor cuente con una sub-línea OPEX habilitada, amparada por un Promotor institucional y una Línea OPEX de origen. Esta consola actúa como el panel de supervisión de dicha cuádrupla contractual antes de la emisión de solicitudes de compra y contratos marco.

```mermaid
flowchart TD
    subgraph UI ["Consola de Consulta y Mantenimiento"]
        A["Acceso a /presupuesto/linea-opex-proveedor"] --> B["Panel de Filtros Multicriterio"]
        B --> C["tblLineaOpexProv (Grilla Principal)"]
    end

    subgraph Operations ["Filtros y Consultas"]
        B --> D["Filtro por Línea Proveedor (Texto)"]
        B --> E["Filtro por Promotor (Dropdown)"]
        B --> F["Filtro por Empresa Colaboradora (Dropdown)"]
        B --> G["Filtro por Estado de Vigencia (Activo/Inactivo)"]
    end

    subgraph Actions ["Navegación a Acciones Derivadas"]
        C --> H["Botón 'Registrar Asignación' -> HU-MAS-081"]
        C --> I["Botón Icono Editar -> HU-MAS-082"]
        C --> J["Botón 'Carga Masiva Excel' -> HU-MAS-083"]
    end
```

---

## 2. Actores y Roles de Usuario

- **Analista GETEC (Finanzas):** Custodia y audita los techos de gasto operativo asignados a cada contratista, validando su correspondencia con la línea matriz de origen.
- **Supervisor de Finanzas:** Aprueba las parametrizaciones y revisa los reportes consolidados de disponibilidad OPEX.
- **Gestor Integratel (Despliegue):** Consulta la habilitación presupuestal de las contratas antes de planificar asignaciones de servicio.
- **Gestor Móvil:** Revisa las líneas operativas asociadas al despliegue de estaciones y cuadrillas móviles.
- **Administrador del Sistema:** Otorga permisos de acceso y brinda soporte operativo.

---

## 3. Precondiciones y Disparadores

### Precondiciones
1. El usuario debe poseer una sesión válida y encontrarse perfilado con el rol correspondiente (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL` o `ROLE_ADMINISTRADOR`).
2. Los promotores institucionales, las líneas OPEX de origen y las Empresas Colaboradoras deben estar previamente registradas en los catálogos maestros.

### Disparadores
- El operador ingresa a la opción de menú "Mantenimiento Línea OPEX Proveedor" (`/presupuesto/linea-opex-proveedor`).
- El operador modifica los criterios de filtro y pulsa el botón "Filtrar".

---

## 4. Matriz de Controles y Componentes de Interfaz

| Identificador Control | Tipo de Elemento UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento y Validación |
|---|---|:---:|---|---|
| `pnlFiltrosLineaOpexProv` | Panel Contenedor | Sí | Agrupa los filtros de búsqueda superior y botones de acción. | Tarjeta con fondo destacado y layout horizontal responsivo. |
| `txtFiltroLineaProv` | Cuadro de Texto | No | Filtra por código o descripción de la línea OPEX del proveedor. Eventos `input`, `blur`. | Alfanumérico, insensible a mayúsculas/minúsculas. |
| `cboFiltroPromotor` | Selector Dropdown | No | Filtra por Promotor institucional de inversión. Evento `selectionChange`. | Despliega catálogo de promotores activos. Opción por defecto: "Todos". |
| `cboFiltroProveedor` | Selector Dropdown | No | Filtra por Empresa Colaboradora (EECC). Evento `selectionChange`. | Búsqueda incremental por razón social de contrata homologada. |
| `cboFiltroEstado` | Selector Dropdown | No | Filtra por estado de vigencia. Evento `selectionChange`. | Opciones: "Todos", "Activo", "Inactivo". |
| `btnFiltrarLineaOpexProv` | Botón de Acción Principal | Sí | Dispara la consulta filtrada en base de datos. Evento `click`. | Activa spinner de carga y refresca los datos de `tblLineaOpexProv`. |
| `btnLimpiarFiltros` | Botón de Acción Secundaria | No | Restablece los filtros a sus valores predeterminados. Evento `click`. | Limpia campos y recarga el listado completo. |
| `btnAbrirModalNuevo` | Botón de Acción Primaria | No | Redirige o abre el diálogo de registro unitario (`HU-MAS-081`). Evento `click`. | Visible solo para roles con scope de creación/escritura. |
| `btnIrCargaMasiva` | Botón de Navegación | No | Redirige hacia la consola de carga masiva Excel (`HU-MAS-083`). Evento `click`. | Visible solo para roles con permisos de importación masiva. |
| `tblLineaOpexProv` | Grilla de Datos (MatTable) | Sí | Despliega las asignaciones de líneas OPEX por proveedor. Eventos `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50 registros) con ordenamiento por cabeceras. |
| `lblItemNumero` | Etiqueta Numérica | Sí | Número correlativo ordinal de fila. | Consecutivo numérico ascendente en la grilla. |
| `lblPromotor` | Etiqueta de Texto | Sí | Denominación del Promotor asignado. | Texto descriptivo (ej. "Telefónica del Perú"). |
| `lblLineaOrigen` | Etiqueta de Texto | Sí | Denominación de la Línea OPEX de origen matriz. | Texto descriptivo de la partida matriz. |
| `lblProveedor` | Etiqueta de Texto | Sí | Razón social de la Empresa Colaboradora homologada. | Tipografía destacada en negrita. |
| `lblLineaProv` | Etiqueta de Texto | Sí | Código y descripción de la Línea OPEX del proveedor. | Formato destacado monoespaciado. |
| `lblEstadoBadge` | Badge Semántico | Sí | Informa la condición operativa de la asignación. | Verde para `ACTIVO`, Gris/Rojo para `INACTIVO`. |
| `btnAccionEditar` | Botón Icono en Fila | No | Invoca modal de edición/suspensión lógica (`HU-MAS-082`). Evento `click`. | Habilitado para usuarios con rol de escritura. |
| `spnCargandoLineaProv` | Indicador de Progreso | No | Señal visual animada de consulta en curso. | Spinner circular superpuesto en la grilla. |
| `tstNotificacionLineaProv` | Notificación Flotante (Toast) | No | Feedback visual tras operaciones exitosas o fallidas. | Notificación temporal en esquina superior derecha. |

---

## 5. Reglas de Negocio Específicas

### RN-MAS-010: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX
La consola administra de forma exclusiva líneas presupuestarias de gasto operativo (**OPEX**). No se admiten imputaciones ni consultas de elementos de capitalización CAPEX (PEPs o Grafos WBS).

### RN-MAS-022: Validación de Disponibilidad Presupuestal y Vigencia de Contrato Marco
La visualización refleja el estado formal de las contratas homologadas y sus líneas autorizadas para emitir solicitudes de compra OPEX, garantizando que solo proveedores con estado `ACTIVO` puedan operar en el sistema de abastecimiento.

### RN-GLO-001: Auditoría Inmutable
Los registros visualizados en la grilla exponen su fecha de registro y usuario creador, garantizando la trazabilidad histórica de cada asignación contractual.

### RN-GLO-002: Prerrequisito de Autenticación y Rol Activo RBAC/JWT
El acceso a la consola exige que el usuario posea una sesión autenticada vigente y cuente con el permiso explícito `mas_despliegue:presupuesto:linea_opex_proveedor:read` (equivalente al permiso DB 344 en módulo 319 del sistema legacy).

---

## 6. Mensajería del Sistema

| Código de Mensaje | Tipo | Texto Oficial | Condición de Despliegue |
|---|:---:|---|---|
| `MSG-MAS-SUC-080` | Éxito | *"Consulta de Líneas OPEX por Proveedor realizada exitosamente."* | Se despliega en notificación toast tras la carga satisfactoria de la grilla. |
| `MSG-MAS-PRV-001` | Error de Sesión | *"Su sesión ha expirado, ingrese nuevamente."* | Notifica la caducidad del token de autenticación del usuario. |
| `MSG-MAS-PRV-002` | Error de Autorización | *"Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX por Proveedor."* | Aparece si el usuario intenta acceder a la consola sin el scope RBAC necesario. |
| `MSG-MAS-PRV-005` | Error Técnico | *"Hubo un error al consultar las líneas OPEX por proveedor."* | Se muestra si la llamada al backend no puede completarse por falla de infraestructura. |
| `MSG-MAS-ERR-080` | Informativo / Vacío | *"No se encontraron registros que coincidan con los criterios de búsqueda ingresados."* | Se visualiza en la grilla cuando la búsqueda no arroja coincidencias. |

---

## 7. Flujo Operativo y Casos de Uso

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Finanzas
    participant Interfaz as Consola /linea-opex-proveedor (Angular 18+)
    participant Backend as Backend ms-obras-mas-despliegue
    participant BD as Aurora PostgreSQL 16

    Operador->>Interfaz: Ingresa a la consola de Líneas OPEX por Proveedor
    Interfaz->>Backend: GET /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor?page=0&size=20<br>(Bearer JWT)
    Backend->>BD: SELECT con JOIN a promotor, lineaopex_origen y empresa_colaboradora
    BD-->>Backend: Retorna lista de asignaciones y total de registros
    Backend-->>Interfaz: HTTP 200 OK con JSON paginado
    Interfaz-->>Operador: Renderiza grilla tblLineaOpexProv con badges de estado
    Interfaz-->>Operador: Notifica toast MSG-MAS-SUC-080

    opt Filtrado por Proveedor o Línea
        Operador->>Interfaz: Selecciona Proveedor en cboFiltroProveedor o digita texto en txtFiltroLineaProv
        Operador->>Interfaz: Presiona botón "Filtrar"
        Interfaz->>Backend: GET /linea-opex-proveedor con parámetros de filtro
        Backend->>BD: Ejecuta consulta filtrada
        BD-->>Backend: Retorna resultados
        Backend-->>Interfaz: HTTP 200 OK
        Interfaz-->>Operador: Actualiza grilla con registros coincidentes
    end
```

---

## 8. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
@HU-MAS-080 @smoke @happy_path
Escenario: Consulta general exitosa de asignaciones de Líneas OPEX por Proveedor
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_opex_proveedor:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex-proveedor"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblLineaOpexProv" con las asignaciones vigentes
  Y muestra las columnas NRO, PROMOTOR, LINEA OPEX ORIGEN, PROVEEDOR, LINEA OPEX PROV., ESTADO y ACCIÓN

@HU-MAS-080 @happy_path @filter
Escenario: Filtrado dinámico por texto de Línea OPEX Proveedor
  Dado que la grilla "tblLineaOpexProv" contiene múltiples asignaciones registradas
  Cuando el operador ingresa "FIBRA" en el campo "txtFiltroLineaProv"
  Y presiona el botón "btnFiltrarLineaOpexProv"
  Entonces el sistema ejecuta la consulta filtrada en base de datos
  Y actualiza la grilla mostrando únicamente los registros cuya línea opex proveedor contenga "FIBRA"
  Y mantiene los valores de paginación sincronizados

@HU-MAS-080 @happy_path @clear_filters
Escenario: Limpieza de filtros y restauración de catálogo completo
  Dado que la grilla se encuentra filtrada con resultados parciales
  Cuando el operador presiona el botón "btnLimpiarFiltros"
  Entonces el sistema restablece todos los campos de búsqueda a su estado inicial
  Y consulta nuevamente el catálogo maestro sin restricciones
  Y despliega la totalidad de registros disponibles

@HU-MAS-080 @negative @empty_results
Escenario: Búsqueda sin coincidencias en catálogo
  Dado que el operador ingresa un criterio inexistente "ZZZ9999" en "txtFiltroLineaProv"
  Cuando presiona el botón "btnFiltrarLineaOpexProv"
  Entonces la grilla muestra un estado vacío con el mensaje "MSG-MAS-ERR-080"
  Y el indicador de registros totales refleja "0 resultados encontrados"

@HU-MAS-080 @negative @security @rbac
Escenario: Bloqueo de acceso a usuario sin permisos RBAC correspondientes
  Dado que un usuario autenticado carece del scope "mas_despliegue:presupuesto:linea_opex_proveedor:read"
  Cuando intenta navegar directamente a la URL "/presupuesto/linea-opex-proveedor"
  Entonces el sistema bloquea la renderización de la vista
  Y despliega la alerta "MSG-MAS-PRV-002"
  Y redirige la sesión hacia la página de inicio o login
```

---

## 9. Manejo de Errores y Excepciones Funcionales

- **Búsqueda sin coincidencias:** Si los filtros aplicados no retornan registros, se exhibe un contenedor centrado con el mensaje informativo `MSG-MAS-ERR-080`.
- **Sesión caducada:** Si el token JWT expira durante la operación, se muestra el mensaje `MSG-MAS-PRV-001` y se redirige al login corporativo.
- **Error en carga de catálogos:** Si los selectores de promotores o proveedores no pueden cargar sus opciones, se muestra un indicador de reintento manteniendo la grilla visible.

---

## 10. Requisitos de Accesibilidad y Usabilidad

- **Navegación accesible:** Tabla con encabezados semánticos (`scope="col"`), soporte para navegación por teclado en filtros y paginador.
- **Diseño responsivo:** Adaptación de columnas en pantallas móviles y tablets, permitiendo ocultar columnas secundarias mediante menú contextual de densidad.
- **Contraste de estados:** Badges de condición operativa con alto contraste (verde esmeralda para `ACTIVO` y gris carbón/rojo para `INACTIVO`).
- **Atajos de teclado:** Disparo de consulta inmediata pulsando `Enter` desde el campo de texto de filtro.

