# HU-MAS-072: Consola y Parametrización de Cuentas Contables por Producto OPEX (Gasto Corriente)
## Especificación Funcional

---

## 1. Declaración de la Historia y Propósito de Negocio

### 1.1 Declaración Formal de Requerimiento
* **Como:** Analista GETEC o Supervisor Financiero de Más Despliegue,
* **Quiero:** Consultar en una grilla interactiva el catálogo de Cuentas Contables asociadas a Identificadores de Producto OPEX, registrar nuevas correspondencias mediante un diálogo modal y editar la descripción operativa o el ID de Producto asignado a cuentas existentes,
* **Para:** Mantener sincronizada la derivación automática de imputaciones contables en obras financiadas con gasto operativo (contratos marco SBE), garantizando que las liquidaciones y cotizaciones de compra OPEX hereden correctamente el ID de Producto homólogo a partir de la cuenta asignada.

### 1.2 Propósito Estratégico y Justificación de Negocio
En la gestión de obras de Más Despliegue bajo financiamiento operativo (**OPEX**), la normativa corporativa estipula que a partir de la Cuenta Contable asignada a la partida (por ejemplo para el contrato marco SBE), el sistema debe identificar automáticamente la familia o Identificador de Producto correspondiente.

Esta funcionalidad centraliza en una consola unificada la administración de dicha correspondencia, erradicando discrepancias contables y evitando errores manuales al momento de generar pedidos de compra y certificar obras operativas.

---

## 2. Alcance Operativo y Bounded Context

### 2.1 Bounded Context y Dominio
* **Dominio Funcional:** Más Despliegue (`mas_despliegue`).
* **Subdominio / Bounded Context:** Administrativo / Presupuesto y Finanzas OPEX (`presupuesto`).
* **Módulo Operativo:** Mantenimiento de Identificadores de Producto y Cuentas Contables (`mant_id_producto`).
* **Flujo Maestro:** `FLUJO-MAS-ADM-PRE-ID-PRODUCTO` (Mantenimiento ID Producto CAPEX y OPEX).

### 2.2 Fronteras del Alcance (In Scope / Out of Scope)
* **Dentro del Alcance (In Scope):**
  * Consulta paginada y filtrada del catálogo de Cuentas Contables vinculadas a productos operativos.
  * Búsqueda dinámica por número de cuenta contable y código de producto.
  * Registro unitario interactivo de nuevas asignaciones mediante diálogo modal emergente.
  * Validación estricta de no duplicidad de Cuenta Contable antes de persistir.
  * Modificación de la descripción funcional e ID de Producto sobre cuentas contables existentes.
  * Bloqueo del campo Cuenta Contable en modo edición para salvaguardar la clave de imputación histórica.
  * Notificaciones visuales de confirmación, éxito y advertencia de negocio.
* **Fuera del Alcance (Out of Scope):**
  * Catálogo de Identificadores de Producto de inversión CAPEX (gobernado en `HU-MAS-071`).
  * Creación y asignación de techos presupuestales por fase (atendido en `HU-MAS-065` a `HU-MAS-068`).
  * Mantenimiento de combinatorias contables CECO / PEP / Área Funcional (atendido en `HU-MAS-058` a `HU-MAS-060`).

---

## 3. Desglose Exhaustivo de Componentes de Interfaz

### 3.1 Estándar de Controles UI
La interfaz de usuario sigue los lineamientos de diseño corporativo y el estándar canónico de nomenclatura:

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa | Comportamiento y Validación |
| :--- | :--- | :---: | :--- | :--- |
| `tabProductosOpex` | Pestaña de Navegación | **Sí** | Conmuta a la consola de cuentas y productos de gasto operativo. | Muestra la grilla operativa y activa controles de gestión OPEX. |
| `pnlFiltrosProductoOpex` | Panel Contenedor | **Sí** | Agrupa los criterios de búsqueda superior y botón de alta. | Tarjeta superior con diseño responsivo. |
| `txtFiltroCuentaContable` | Entrada Numérica | **No** | Filtra por código de Cuenta Contable. | Acepta caracteres numéricos; búsqueda por coincidencia exacta o prefija. |
| `txtFiltroIdProductoOpex` | Entrada de Texto | **No** | Filtra por identificador de producto homólogo. | Filtro alfanumérico en caliente o por confirmación. |
| `btnFiltrarProductoOpex` | Botón Principal | **Sí** | Ejecuta la consulta filtrada de cuentas OPEX. | Refresca los registros de la grilla de datos. |
| `btnLimpiarFiltrosOpex` | Botón Secundario | **No** | Limpia los filtros y restaura la vista completa. | Resetea las cajas de texto y recarga la consulta por defecto. |
| `btnAbrirModalRegOpex` | Botón de Acción Modal | **No** | Despliega el formulario emergente para dar de alta una nueva relación. | Disponible para usuarios con privilegios de escritura. |
| `tblCuentasProductoOpex` | Grilla de Datos | **Sí** | Despliega el catálogo de Cuentas Contables y productos asociados. | Tabla paginada (10, 25, 50 registros) con ordenamiento de columnas. |
| `lblItemNumeroOpex` | Etiqueta en Fila | **Sí** | Número ordinal secuencial de la fila. | Conteo visual correlativo ascendente. |
| `lblCuentaContableOpex` | Etiqueta en Fila | **Sí** | Muestra el código numérico de la Cuenta Contable. | Formato destacado monospace (ej. `63110101`). |
| `lblIdProductoOpex` | Etiqueta en Fila | **Sí** | Muestra el código del producto homologado. | Texto alfanumérico visible. |
| `lblDescProductoOpex` | Etiqueta en Fila | **Sí** | Detalle descriptivo de la operación de producto. | Texto descriptivo con tooltip informativo en caso de truncamiento. |
| `bdgEstadoProductoOpex` | Badge Semántico | **Sí** | Muestra el estado operativo de la asignación. | Verde para ACTIVO, gris para INACTIVO. |
| `icnEditarProductoOpex` | Icono Interactivo | **No** | Abre el formulario modal en modo modificación. | Carga la fila seleccionada y bloquea el campo Cuenta Contable. |
| `mdlProductoOpex` | Diálogo Modal | **Sí** | Ventana emergente para registrar o editar una cuenta por producto. | Modal con fondo oscurecido; cierre por botón o Escape. |
| `frmProductoOpex` | Formulario Reactivo | **Sí** | Contenedor de validaciones en tiempo real para el alta/edición. | Bloquea el botón guardar mientras existan errores de validación. |
| `txtModalCuentaContable` | Entrada Numérica | **Sí** | Captura la Cuenta Contable de gasto operativo. | Obligatorio, 6 a 12 dígitos numéricos. Solo lectura en edición. |
| `txtModalIdProductoOpex` | Entrada de Texto | **Sí** | Captura el ID Producto homólogo. | Obligatorio, alfanumérico de 3 a 30 caracteres. |
| `txtModalDescProductoOpex`| Entrada de Texto | **Sí** | Detalle descriptivo del producto operativo. | Obligatorio, longitud de 3 a 150 caracteres. |
| `btnGuardarProductoOpex` | Botón de Acción Modal | **Sí** | Envía la información para ser persistida. | Deshabilitado si hay campos pendientes o validación fallida. |
| `btnCancelarProductoOpex` | Botón de Cierre | **No** | Cierra el diálogo modal sin almacenar modificaciones. | Descarta los cambios en borrador y restaura la pantalla. |
| `spnCargandoProductoOpex` | Indicador de Progreso | **No** | Informa el procesamiento de la consulta o guardado. | Spinner visual sobre la grilla o botón durante llamadas remotas. |
| `tstNotificacionProductoOpex`| Alerta Flotante Toast | **No** | Despliega notificaciones de éxito o advertencias del sistema. | Toast temporal en la esquina superior derecha. |

---

## 4. Reglas de Negocio Oficiales y Mensajería del Sistema

### 4.1 Catálogo de Reglas de Negocio (SSOT)
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):**  
  En obras OPEX, el catálogo de cuentas por producto es la única fuente de verdad para derivar el Identificador de Producto a partir de la Cuenta Contable de gasto. Queda estrictamente prohibido vincular cuentas corrientes operativas a identificadores de capitalización de obras CAPEX.
* **`RN-MAS-022` (Validación de Unicidad de Cuenta Contable por Producto OPEX):**  
  La Cuenta Contable es el identificador primario de imputación. El sistema no permite el registro de una cuenta contable que ya se encuentre asignada en el catálogo. Si se detecta duplicidad, la operación es rechazada con el mensaje oficial `MSG-MAS-PRD-005`.
* **`RN-GLO-001` (Auditoría Inmutable de Transacciones):**  
  Toda alta y modificación registra de forma automática la estampa de tiempo y el usuario autenticado responsable de la operación.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):**  
  El acceso y uso de la consola requiere credenciales válidas y perfil habilitado (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`).

### 4.2 Mensajería Oficial del Sistema
* `MSG-MAS-SUC-072`: *"Cuenta por Producto OPEX registrada/actualizada exitosamente."*  
  *Tipo:* Notificación Toast Verde (Éxito).
* `MSG-MAS-CNF-072`: *"¿Está seguro de registrar/actualizar la cuenta contable {cuenta} para el ID Producto {id_producto}?"*  
  *Tipo:* Diálogo Modal de Confirmación.
* `MSG-MAS-PRD-001`: *"Su sesión ha expirado, ingrese nuevamente."*  
  *Tipo:* Alerta de Sesión (Seguridad).
* `MSG-MAS-PRD-002`: *"Acceso denegado: no cuenta con privilegios para administrar IDs de Producto."*  
  *Tipo:* Alerta de Autorización (Seguridad).
* `MSG-MAS-PRD-003`: *"Tipo de transacción no válida."*  
  *Tipo:* Alerta de Error de Petición.
* `MSG-MAS-PRD-005`: *"La Cuenta Contable ingresada ya se encuentra asociada a un ID de Producto."*  
  *Tipo:* Alerta de Duplicidad y Bloqueo.
* `MSG-MAS-ERR-072`: *"La Cuenta Contable debe contener entre 6 y 12 dígitos numéricos y la descripción entre 3 y 150 caracteres."*  
  *Tipo:* Alerta de Validación de Formulario.

---

## 5. Flujo Operativo y Navegación Paso a Paso

```mermaid
flowchart TD
    subgraph Paso1 ["Paso 1: Acceso y Selección de Pestaña OPEX"]
        A(["🟢 Inicio: Consola de Mantenimiento"]) --> B["Navegar a Pestaña Cuentas OPEX"]
        B --> C{"❓ ¿Autenticado con Permisos?"}
        C -- "No" --> D["🔴 Error MSG-MAS-PRD-002"]
        C -- "Sí" --> E["Cargar Grilla tblCuentasProductoOpex"]
    end

    subgraph Paso2 ["Paso 2: Consulta y Filtrado"]
        E --> F{"❓ ¿Desea Filtrar?"}
        F -- "Sí" --> G["Ingresar Cuenta o ID Producto y pulsar Filtrar"]
        G --> E
        F -- "No" --> H{"❓ ¿Acción Operativa?"}
    end

    subgraph Paso3 ["Paso 3: Alta o Modificación de Asignación"]
        H -- "Registrar Nueva Cuenta" --> I["Abrir Modal: Cuenta Contable Editable"]
        I --> J["Ingresar Cuenta, ID Producto y Descripción"]
        J --> K{"❓ ¿Cuenta Duplicada?"}
        K -- "Sí" --> L["⚠️ Bloqueo: Mostrar MSG-MAS-PRD-005"]
        L --> J
        K -- "No" --> M["Persistir Registro con Estado ACTIVO"]

        H -- "Editar Registro" --> N["Abrir Modal: Cuenta Contable Bloqueada"]
        N --> O["Modificar ID Producto o Descripción"]
        O --> P["Actualizar Datos del Registro"]
    end

    M --> Q["✅ Notificación MSG-MAS-SUC-072"]
    P --> Q
    Q --> R["🔄 Refrescar Grilla de Datos"]
    R --> S(["🔴 Fin: Operación Concluida"])
```

---

## 6. Casos de Uso y Matriz de Interacciones

### 6.1 Matriz de Casos de Uso
| Caso de Uso | Disparador | Actores | Flujo Principal | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **CU-01: Consulta de Catálogo OPEX** | Clic en pestaña "Cuentas OPEX". | Analista GETEC / Supervisor Finanzas | Consulta automática al servidor y despliegue en tabla paginada. | Grilla con listado ordenado de cuentas y productos. |
| **CU-02: Búsqueda Filtrada** | Ingreso de cuenta o producto y clic en "Filtrar". | Analista GETEC / Supervisor Finanzas | Búsqueda por criterios exactos o parciales. | Grilla filtrada según parámetros especificados. |
| **CU-03: Alta de Nueva Asignación** | Clic en "Registrar Cuenta Producto". | Analista GETEC / Supervisor Finanzas | Ingreso en modal, validación de unicidad y guardado. | Nueva vinculación creada y confirmada en pantalla. |
| **CU-04: Modificación de Registro** | Clic en icono de edición de una fila. | Analista GETEC / Supervisor Finanzas | Edición de descripción o producto con cuenta inmutable. | Registro actualizado y reflejado en la grilla. |
| **CU-05: Intento de Duplicidad** | Guardado de cuenta existente. | Analista GETEC / Supervisor Finanzas | Detección de cuenta duplicada y rechazo de la transacción. | Modal abierto con alerta `MSG-MAS-PRD-005`. |

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-MAS-072 @smoke @happy_path
Escenario: Consulta general exitosa del catálogo de Cuentas Contables por Producto OPEX
  Dado que el Analista GETEC está autenticado con perfil y permisos válidos
  Cuando ingresa a la pestaña "Cuentas OPEX" de la consola de mantenimiento
  Entonces el sistema valida su acceso satisfactoriamente
  Y despliega la tabla "tblCuentasProductoOpex" con las asignaciones registradas
  Y muestra las columnas NRO, CUENTA CONTABLE, ID PRODUCTO, DESCRIPCIÓN y ACCIÓN

@HU-MAS-072 @happy_path @create
Escenario: Registro exitoso de nueva Cuenta Contable vinculada a un ID Producto OPEX
  Dado que el usuario tiene abierto el diálogo modal "mdlProductoOpex" en modo nuevo registro
  Cuando digita la cuenta "63110199" en "txtModalCuentaContable"
  Y escribe "OPEX_BANDA_ANCHA_SBE" en "txtModalIdProductoOpex"
  Y escribe "SERVICIO DE ENLACES DEDICADOS OPEX" en "txtModalDescProductoOpex"
  Y presiona el botón "btnGuardarProductoOpex"
  Entonces el sistema valida que la cuenta "63110199" no existe previamente en el catálogo
  Y registra la asignación con estado ACTIVO
  Y cierra el diálogo modal
  Y presenta la notificación de éxito "MSG-MAS-SUC-072"
  Y la tabla de datos muestra inmediatamente el nuevo registro incorporado

@HU-MAS-072 @happy_path @update
Escenario: Edición de ID Producto y descripción con Cuenta Contable inmutable
  Dado que se visualiza una fila con la cuenta contable "63110101"
  Cuando el usuario pulsa el icono de edición correspondiente
  Entonces se abre el diálogo modal con el campo "txtModalCuentaContable" en modo de solo lectura
  Cuando modifica el ID Producto a "OPEX_SBE_CORPORATIVO_V2" y la descripción a "MANTENIMIENTO RED SBE V2"
  Y confirma la operación mediante "btnGuardarProductoOpex"
  Entonces el sistema actualiza la información del registro
  Y cierra el diálogo modal
  Y despliega la confirmación "MSG-MAS-SUC-072"
  Y la fila en la tabla refleja los nuevos valores editados

@HU-MAS-072 @negative @business_rule
Escenario: Rechazo de alta por colisión de Cuenta Contable preexistente
  Dado que en el catálogo ya existe la cuenta contable "63110101"
  Cuando el usuario intenta dar de alta una nueva asignación utilizando la misma cuenta "63110101"
  Y presiona el botón "btnGuardarProductoOpex"
  Entonces el sistema detecta la duplicidad según la regla "RN-MAS-022"
  Y cancela la persistencia de los datos
  Y despliega la advertencia oficial "MSG-MAS-PRD-005"
  Y conserva el formulario modal abierto para permitir la rectificación del código

@HU-MAS-072 @negative @validation
Escenario: Validación de entrada numérica obligatoria en Cuenta Contable
  Dado que el usuario se encuentra completando el formulario de alta
  Cuando intenta escribir caracteres no numéricos o ingresa una cuenta de menos de 6 dígitos
  Entonces el sistema resalta el campo como inválido
  Y muestra el mensaje de advertencia reactiva "MSG-MAS-ERR-072"
  Y mantiene deshabilitado el botón "btnGuardarProductoOpex"

@HU-MAS-072 @alternative @cancel
Escenario: Cancelación voluntaria del registro sin aplicar cambios
  Dado que el usuario ingresó información en el modal de alta o edición
  Cuando pulsa el botón "btnCancelarProductoOpex" o presiona la tecla Escape
  Entonces el diálogo modal se cierra de forma inmediata
  Y no se aplica ninguna modificación sobre el catálogo
```

---

## 8. Matriz de Trazabilidad y Dependencias

| Elemento Origen | Identificador | Relación Funcional | Impacto |
| :--- | :--- | :--- | :--- |
| **Épica Padre** | `HL-134` | Contenedor macro de mantenimiento de presupuestos y enlaces operativos. | Agrupación estratégica. |
| **Historia Hermana** | `HU-MAS-071` | Mantenimiento de IDs de Producto de inversión (CAPEX). | Comparte la misma consola bimodal. |
| **Proceso Siguiente** | `Registro Obra Pin` | Creación y cotización de obras OPEX. | Consume la correspondencia cuenta-producto para imputaciones. |
| **Regla de Negocio** | `RN-MAS-010` | Imputación excluyente OPEX vs CAPEX. | Obliga a derivar el producto desde la cuenta en obras OPEX. |
| **Regla de Negocio** | `RN-MAS-022` | Unicidad de cuenta contable por producto. | Salvaguarda la unicidad de imputación contable. |

---

## 9. Supuestos de Negocio y Precondiciones

1. **Precondición de Seguridad:** El usuario debe contar con credenciales corporativas válidas y perfiles asignados con privilegios de administración presupuestaria.
2. **Definición de Cuentas Contables:** Las cuentas contables asignadas deben corresponder al plan contable corporativo de Telefónica y estar asociadas a líneas de gasto operativo.
3. **Consistencia de Integración:** La asignación cuenta-producto se utiliza de manera automatizada al registrar órdenes de compra y cotizar partidas operativas de Más Despliegue.

---

## 10. Criterios de Calidad y Definición de Terminado (DoD Funcional)

* [x] Cero mención a tecnologías de almacenamiento físico, SQL, DDL o código técnico en la especificación funcional.
* [x] Redacción orientada 100% al valor de negocio y a los roles operativos de GETEC y Finanzas.
* [x] Matriz de componentes de interfaz estandarizada con prefijos Java/.NET.
* [x] Casos de prueba BDD Gherkin exhaustivos que cubren caminos felices, validaciones de formato, duplicidad y cancelaciones.
* [x] Aislamiento estricto del dominio Más Despliegue (`mas_despliegue`) sin mezcla con dominios externos.

