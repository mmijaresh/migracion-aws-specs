# Especificación Funcional - HU-MAS-081: Registro Unitario Interactivo de Asignación Cuádrupla Promotor-Línea-Proveedor

## 1. Propósito y Objetivos de Negocio

El objetivo principal de esta Historia de Usuario es proporcionar a los analistas de Finanzas (GETEC) y supervisores de abastecimiento una interfaz interactiva y guiada mediante diálogo modal para registrar de forma unitaria la asignación cuádrupla de **Línea de Gasto Operativo (OPEX) por Empresa Colaboradora** (módulo legacy `getMantLineaOpexProveedor`, acción `/saveLineaOpexProveedor`).

Este proceso formaliza la asociación entre:
1. **Promotor:** Entidad institucional de inversión (ej. Telefónica del Perú, PangeaCo).
2. **Línea OPEX Origen:** Partida matriz de gasto corriente.
3. **Empresa Colaboradora:** Contratista homologado y activo en el sistema.
4. **Línea OPEX Proveedor:** Sub-línea o código contractual específico autorizado para la contrata.

Al completarse el registro, la contrata queda legal y presupuestariamente habilitada para recibir solicitudes y órdenes de compra OPEX dentro del techo asignado.

```mermaid
flowchart TD
    subgraph UI ["Consola Modal mdlAddLineaOpexProv"]
        A["Apertura del Diálogo Modal"] --> B["Carga de Catálogos Maestros"]
        B --> C["Selección de Promotor y Línea Origen"]
        C --> D["Selección de Empresa Colaboradora"]
        D --> E["Carga reactiva en cascada de Sub-Líneas"]
        E --> F["Selección de Línea OPEX Proveedor"]
    end

    subgraph Validation ["Validaciones y Confirmación"]
        F --> G{"¿Todos los campos completos?"}
        G -- No --> H["Botón Guardar inhabilitado"]
        G -- Sí --> I["Diálogo Confirmatorio MSG-MAS-CNF-081"]
        I --> J["Validación de Unicidad en Backend"]
    end

    subgraph Outcome ["Resultado Operativo"]
        J -- Tupla Duplicada --> K["Alerta MSG-MAS-PRV-009"]
        J -- Tupla Válida --> L["Persistencia en estado ACTIVO"]
        L --> M["Cierre de Modal, Toast MSG-MAS-SUC-081 y Refresco de Grilla"]
    end
```

---

## 2. Actores y Roles de Usuario

- **Analista GETEC (Finanzas):** Responsable de parametrizar y dar de alta las asignaciones de líneas OPEX por contratista.
- **Supervisor de Finanzas:** Supervisa la creación de asignaciones y valida la consistencia con los contratos marco.
- **Administrador del Sistema:** Otorga permisos de creación y gestiona contingencias operativas.

---

## 3. Precondiciones y Disparadores

### Precondiciones
1. El usuario debe poseer una sesión activa con el rol `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS` o `ROLE_ADMINISTRADOR` y contar con permisos de escritura en el módulo de presupuesto OPEX.
2. El Promotor y la Línea OPEX de origen deben existir en los catálogos financieros del sistema.
3. La Empresa Colaboradora debe encontrarse homologada y en estado activo (`ACTIVO`) en el maestro de contratas.

### Disparadores
- El operador hace clic en el botón "+ Registrar Asignación" ubicado en la barra superior de la consola principal (`HU-MAS-080`).

---

## 4. Matriz de Controles y Componentes de Interfaz

| Identificador Control | Tipo de Elemento UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento y Validación |
|---|---|:---:|---|---|
| `mdlAddLineaOpexProv` | Diálogo Modal | Sí | Ventana modal para el registro de la nueva asignación. | Bloquea la pantalla de fondo (backdrop); cierre mediante Cancelar o Escape. |
| `frmAddLineaOpexProv` | Formulario Reactivo | Sí | Gestiona las validaciones y estados de los 4 selectores. | Inválido hasta que los 4 selectores posean un valor válido seleccionado. |
| `cboModalPromotor` | Selector Dropdown | Sí | Selecciona el Promotor institucional. Evento `selectionChange`. | Despliega catálogo de promotores activos. Muestra error `MSG-MAS-PRV-010` si se omite. |
| `cboModalLineaOrigen` | Selector Dropdown | Sí | Selecciona la Línea OPEX Origen. Evento `selectionChange`. | Despliega catálogo de líneas matrices. Muestra error `MSG-MAS-PRV-011` si se omite. |
| `cboModalProveedor` | Selector Dropdown | Sí | Selecciona la Empresa Colaboradora. Evento `selectionChange`. | Lista contratas activas. Al seleccionar, dispara la carga en cascada de sub-líneas. Obligatorio (`MSG-MAS-PRV-012`). |
| `cboModalLineaProv` | Selector Dropdown | Sí | Selecciona la sub-línea autorizada a la contrata. Evento `selectionChange`. | Inicialmente deshabilitado. Se habilita y puebla tras elegir proveedor. Obligatorio (`MSG-MAS-PRV-013`). |
| `spnCargandoSublineas` | Indicador de Progreso | No | Señal visual animada mientras se consultan las sub-líneas. | Spinner integrado dentro del selector `cboModalLineaProv`. |
| `dlgConfirmarAltaAsignacion` | Diálogo de Confirmación | Sí | Solicita confirmación explícita antes de enviar la petición. | Mensaje `MSG-MAS-CNF-081` con botones "Confirmar" y "Cancelar". |
| `btnGuardarAsignacion` | Botón de Acción Principal | Sí | Dispara la confirmación y guarda en el sistema. Evento `click`. | Deshabilitado si el formulario tiene campos vacíos o durante el guardado. |
| `btnCancelarModalAlta` | Botón de Descarte | No | Cierra el diálogo modal sin guardar cambios. Evento `click`. | Restablece los selectores y cierra la ventana emergente. |
| `spnGuardandoAlta` | Indicador de Progreso | No | Feedback visual durante la persistencia. | Spinner sobre el botón "Guardar" para evitar envíos múltiples. |
| `tstNotificacionAlta` | Notificación Flotante (Toast) | No | Alerta temporal tras persistencia exitosa o conflicto. | Mensaje de éxito `MSG-MAS-SUC-081` o error en esquina superior derecha. |

---

## 5. Reglas de Negocio Específicas

### RN-MAS-010: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX
La asignación unitaria aplica exclusivamente a estructuras de gasto corriente (**OPEX**). No se admiten partidas de inversión de capital CAPEX ni elementos WBS en este formulario.

### RN-MAS-022: Validación de Disponibilidad Presupuestal y Vigencia de Contrato Marco
Para vincular una Empresa Colaboradora a una línea OPEX, la contrata debe encontrarse homologada y en estado `ACTIVO` en el maestro general. Si la contrata está inactiva o con contrato vencido, el sistema no la presenta en el selector.

### RN-GLO-001: Auditoría Inmutable
Todo registro nuevo en `lineaopex_proveedor` almacena automáticamente el identificador de usuario (`usuario_registro`), dirección de red y la fecha/hora exacta del servidor, garantizando la trazabilidad de la parametrización.

### RN-GLO-002: Prerrequisito de Autenticación y Rol Activo RBAC/JWT
El guardado exige una sesión válida y la posesión explícita del scope `mas_despliegue:presupuesto:linea_opex_proveedor:create` (equivalente al permiso DB 344 en modo inserción del sistema legacy).

---

## 6. Mensajería del Sistema

| Código de Mensaje | Tipo | Texto Oficial | Condición de Despliegue |
|---|:---:|---|---|
| `MSG-MAS-SUC-081` | Éxito | *"Asignación de Línea OPEX Proveedor registrada exitosamente."* | Aparece en notificación toast tras completarse el registro en base de datos. |
| `MSG-MAS-CNF-081` | Confirmación | *"¿Está seguro de registrar la asignación de Línea OPEX para el Proveedor seleccionado?"* | Se muestra en el diálogo emergente antes de enviar la solicitud al servidor. |
| `MSG-MAS-PRV-001` | Error de Sesión | *"Su sesión ha expirado, ingrese nuevamente."* | Notifica la caducidad del token de autenticación del usuario. |
| `MSG-MAS-PRV-007` | Error Técnico | *"Hubo un error al registrar la linea opex proveedor."* | Se despliega si la transacción falla por contingencias de base de datos o servidor. |
| `MSG-MAS-PRV-009` | Error de Conflicto | *"La asignación ingresada ya existe para este proveedor y línea."* | Aparece si la cuádrupla seleccionada ya se encuentra registrada en el sistema. |
| `MSG-MAS-PRV-010` | Error de Validación | *"Debe seleccionar un Promotor."* | Validación de campo obligatorio en selector de promotor. |
| `MSG-MAS-PRV-011` | Error de Validación | *"Debe seleccionar una Línea OPEX de Origen."* | Validación de campo obligatorio en selector de línea origen. |
| `MSG-MAS-PRV-012` | Error de Validación | *"Debe seleccionar un Proveedor (Empresa Colaboradora)."* | Validación de campo obligatorio en selector de contrata. |
| `MSG-MAS-PRV-013` | Error de Validación | *"Debe seleccionar una Línea OPEX de Proveedor."* | Validación de campo obligatorio en selector de sub-línea proveedor. |

---

## 7. Flujo Operativo y Casos de Uso

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Finanzas
    participant Interfaz as Consola /linea-opex-proveedor
    participant Modal as Modal mdlAddLineaOpexProv
    participant Backend as Backend ms-obras-mas-despliegue
    participant BD as Aurora PostgreSQL 16

    Operador->>Interfaz: Clic en "+ Registrar Asignación"
    Interfaz->>Modal: Abre diálogo modal en blanco
    Modal->>Backend: Solicita catálogos de Promotores, Líneas Origen y Contratas
    Backend-->>Modal: Retorna listas maestras
    
    Operador->>Modal: Selecciona Promotor y Línea OPEX Origen
    Operador->>Modal: Selecciona Empresa Colaboradora (cboModalProveedor)
    Note over Modal: Dispara evento en cascada
    Modal->>Backend: GET /combo-sublineas?idProveedor={id}
    Backend-->>Modal: Retorna sub-líneas autorizadas para la contrata
    Modal-->>Operador: Habilita cboModalLineaProv con opciones
    
    Operador->>Modal: Selecciona Línea OPEX Proveedor
    Note over Modal: Formulario completo: Habilita botón Guardar
    Operador->>Modal: Clic en "Guardar Asignación"
    Modal-->>Operador: Muestra diálogo de confirmación MSG-MAS-CNF-081
    Operador->>Modal: Clic en "Confirmar"
    
    Modal->>Backend: POST /linea-opex-proveedor con payload cuádruple
    Backend->>BD: Valida unicidad (uq_lineaopex_prov_cuadrupla)
    BD-->>Backend: No existe conflicto
    Backend->>BD: INSERT en lineaopex_proveedor con estado ACTIVO (1)
    BD-->>Backend: Registro persistido exitosamente
    Backend-->>Modal: HTTP 201 Created
    Modal-->>Interfaz: Cierra modal, emite toast MSG-MAS-SUC-081 y refresca grilla
```

---

## 8. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
@HU-MAS-081 @smoke @happy_path @create
Escenario: Registro unitario exitoso de asignación de Línea OPEX Proveedor
  Dado que el operador con rol "ROLE_ANALISTA_GETEC" abrió el modal "mdlAddLineaOpexProv"
  Cuando selecciona el promotor "TELEFÓNICA DEL PERÚ" en "cboModalPromotor"
  Y selecciona la línea origen "LINEA OPEX MÓVIL 2026" en "cboModalLineaOrigen"
  Y selecciona la contrata "COBRA PERÚ S.A." en "cboModalProveedor"
  Y reactivamente se cargan y selecciona la sub-línea "INSTALACIONES PLANTA INTERNA" en "cboModalLineaProv"
  Y presiona el botón "btnGuardarAsignacion"
  Y confirma la acción en el diálogo "dlgConfirmarAltaAsignacion"
  Entonces el sistema valida la no existencia previa de la tupla
  Y persiste el nuevo registro en la entidad "lineaopex_proveedor" con estado "ACTIVO"
  Y cierra el diálogo modal
  Y muestra la notificación toast de éxito "MSG-MAS-SUC-081"
  Y la consola principal refresca la grilla mostrando la nueva asignación registrada

@HU-MAS-081 @happy_path @cascade
Escenario: Carga reactiva en cascada de sub-líneas autorizadas por proveedor
  Dado que el operador tiene abierto el formulario en "mdlAddLineaOpexProv"
  Y el selector "cboModalLineaProv" se encuentra inicialmente deshabilitado
  Cuando el operador selecciona una Empresa Colaboradora en "cboModalProveedor"
  Entonces el sistema despliega el indicador "spnCargandoSublineas"
  Y realiza la petición al catálogo de sub-líneas de dicha contrata
  Y habilita el control "cboModalLineaProv" poblando las opciones disponibles asociadas

@HU-MAS-081 @negative @validation
Escenario: Bloqueo de guardado ante omisión de campos requeridos
  Dado que el operador abrió el modal de alta
  Cuando intenta pulsar "btnGuardarAsignacion" sin haber completado los 4 selectores obligatorios
  Entonces el botón de guardado permanece deshabilitado
  Y los selectores vacíos se resaltan con borde de error y mensaje de campo obligatorio

@HU-MAS-081 @negative @duplicate
Escenario: Detección y rechazo de asignación cuádrupla duplicada
  Dado que ya existe en el sistema una asignación activa para el Promotor "1", Línea Origen "10", Contrata "5" y Línea Prov "20"
  Cuando el analista intenta registrar nuevamente exactamente la misma cuádrupla y confirma el guardado
  Entonces el backend detecta el conflicto de unicidad
  Y responde con código HTTP 409 Conflict y el mensaje "MSG-MAS-PRV-009"
  Y el modal permanece abierto permitiendo al usuario corregir los valores sin perder los datos ingresados

@HU-MAS-081 @alternative @cancel
Escenario: Cancelación voluntaria del registro sin persistencia
  Dado que el operador completó parcialmente o en su totalidad los selectores en el modal
  Cuando pulsa el botón "btnCancelarModalAlta" o presiona la tecla Escape
  Entonces el diálogo modal se cierra de forma inmediata
  Y no se realiza ninguna modificación en la base de datos
```

---

## 9. Manejo de Errores y Excepciones Funcionales

- **Contrata sin sub-líneas autorizadas:** Si la contrata seleccionada no cuenta con sub-líneas configuradas en el maestro, el selector `cboModalLineaProv` se habilita mostrando la leyenda *"Sin sub-líneas disponibles para este proveedor"* y el botón "Guardar" permanece bloqueado.
- **Asignación duplicada:** Si se intenta registrar una combinación ya existente en la base de datos, el modal no se cierra y muestra en rojo la alerta `MSG-MAS-PRV-009`, permitiendo al usuario cambiar cualquiera de los selectores.
- **Interrupción de red:** Si la petición de guardado falla por timeout o pérdida de conexión, el spinner de guardado se oculta y se presenta la notificación de error `MSG-MAS-PRV-007` sin perder los datos previamente seleccionados.

---

## 10. Requisitos de Accesibilidad y Usabilidad

- **Foco automático en primer selector:** Al abrirse el modal, el cursor se sitúa de inmediato en `cboModalPromotor`.
- **Navegación secuencial por teclado:** El usuario puede alternar entre los selectores mediante la tecla `Tab`, desplegar las listas con `Espacio` o `Flecha Abajo` y confirmar con `Enter`.
- **Atajo de escape:** El diálogo se cierra inmediatamente al pulsar la tecla `Escape`.
- **Etiquetas ARIA:** Cada selector cuenta con `aria-required="true"`, `aria-describedby` y estados accesibles para lectores de pantalla.

