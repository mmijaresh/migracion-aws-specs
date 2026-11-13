---
id: HU-MAS-029
title: "Especificación Funcional: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX con Imputación Contable y Gobernanza B2B"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-029 -- Especificación Funcional: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX con Imputación Contable y Gobernanza B2B

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Usuarios Clave de Negocio (TDP / GETEC).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 1: Consulta y Filtrado Multicriterio)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`)  
> **Sistema Target:** Consola Unificada de Órdenes de Compra Más Despliegue (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional digitaliza la consola central de supervisión, auditoría de imputación contable y resolución de solicitudes de Orden de Compra operadas bajo gasto corriente (**OPEX**) en Más Despliegue. Permite a los gestores de proyecto, administradores contractuales y analistas de finanzas monitorear integralmente el ciclo de vida de las solicitudes, verificar la correspondencia de las cuatro dimensiones de gasto contable (`Línea OPEX`, `Centro de Costos - CECO`, `Cuenta Contable` y `Área Funcional`) requeridas por Telefónica (`RN-MAS-024`), y aplicar políticas de gobernanza que segregan las obras de clientes corporativos B2B (`RN-GLO-003`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor de Despliegue, Administrador de Órdenes de Compra o Analista de Gestión Económica y Finanzas.
* **Quiero:** Disponer de una bandeja interactiva con filtros combinados (Estado de solicitud, Promotores con filtro por rol B2B, Gerencia, Código de Solicitud y Código Itemplan), ejecutar consultas ágiles y visualizar la grilla paginada con los datos contractuales, montos valorizados e imputación financiera.
* **Para:** Identificar de forma oportuna las solicitudes pendientes de atención individual, validar adendas por edición de montos, emitir certificaciones contables, tramitar bajas de posiciones o suspender solicitudes derivadas a quiebres presupuestales con estricto apego a las normas financieras corporativas.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas en la Consola |
|---|---|---|
| **Gestor de Despliegue** | `ROLE_GESTOR_DESPLIEGUE` | Consulta y seguimiento de solicitudes OPEX de su área operativa; auditoría de montos y avance de obras. |
| **Administrador de OC** | `ROLE_ADMIN_OC` | Supervisión general de la bandeja, validación de adendas de edición, registro de códigos de certificación, tramitación de anulaciones y derivación a quiebres OPEX. |
| **Analista GETEC** | `ROLE_GETEC` | Auditoría de imputación contable cuatridimensional, conciliación de importes contra SAP y control de quiebres presupuestales. |
| **Operador B2B Exclusivo** | Perfil B2B (`custom:b2b_access == ONLY_B2B`) | Supervisión restringida de órdenes de compra exclusivamente asociadas a clientes corporativos B2B (`RN-GLO-003`). |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe encontrarse autenticado en la plataforma y contar con el permiso funcional asignado para la bandeja de Órdenes de Compra OPEX.
2. Deben existir solicitudes de Orden de Compra registradas en el sistema originadas por el flujo de obras de despliegue móvil bajo modalidad presupuestaria OPEX.
3. El catálogo de combinatorias contables (Línea OPEX, CECO, Cuenta y Área Funcional) debe encontrarse activo y homologado con las cuentas corporativas de Telefónica (`RN-MAS-024`).

### 3.2 Disparadores
* El usuario navega en el menú lateral hacia: **Módulo Administrativo $\rightarrow$ Gestión de Órdenes de Compra $\rightarrow$ Bandeja OPEX**.
* Notificación del sistema o derivación desde la bandeja de validación técnica indicando solicitudes pendientes de regularización contable.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Filtro de Gobernanza B2B"]
        start_node(["🟢 Inicio: Acceso a Bandeja OPEX"]) --> check_auth{"¿Usuario Autenticado y Autorizado?"}
        check_auth -- "No" --> err_auth["🔴 Bloqueo: Mensaje de Sesión Expirada"]
        check_auth -- "Sí" --> eval_b2b{"¿Posee Acceso Exclusivo B2B?"}
        eval_b2b -- "Sí (ONLY_B2B)" --> lock_b2b["🔒 Fijar y Bloquear Selector en Promotor B2B"]
        eval_b2b -- "No (ALL_EXCEPT_B2B)" --> exclude_b2b["🚫 Excluir Promotor B2B del Selector"]
        eval_b2b -- "Total (UNRESTRICTED)" --> all_b2b["🔓 Cargar Catálogo Completo de Promotores"]
        lock_b2b --> show_filters["📋 Desplegar Consola con Filtros"]
        exclude_b2b --> show_filters
        all_b2b --> show_filters
    end

    subgraph S2 ["2. Configuración de Filtros y Búsqueda"]
        show_filters --> select_params["📝 Configurar Criterios: Estado, Gerencia, Solicitud, Itemplan"]
        select_params --> click_search["👆 Clic en botón 'Consultar'"]
        click_search --> validate_inputs{"¿Parámetros Válidos?"}
        validate_inputs -- "No" --> err_format["⚠️ Notificar Formato Inválido"]
        validate_inputs -- "Sí" --> load_records["⏳ Consultar Solicitudes OPEX en el Sistema"]
    end

    subgraph S3 ["3. Presentación e Interacción en Grilla"]
        load_records --> records_found{"¿Existen Solicitudes Coincidentes?"}
        records_found -- "No" --> show_empty["ℹ️ Mensaje: 'No se encontraron solicitudes'"]
        records_found -- "Sí" --> display_grid["📊 Renderizar Grilla con Combinatoria Contable"]
        display_grid --> render_actions["🔘 Presentar Botones de Acción Contextuales"]
        render_actions --> end_node(["🔴 Fin: Consola Lista para Gestión"])
    end
```

---

## 5. Descripción Detallada del Flujo Funcional

### 5.1 Flujo Principal: Consulta y Supervisión Multicriterio (Happy Path)
1. **Acceso a la Consola:** El usuario accede a la vista de Bandeja OPEX. El sistema valida las credenciales y evalúa los atributos de perfil corporativo.
2. **Evaluación de Gobernanza B2B (`RN-GLO-003`):**
   - Si el perfil corresponde a un operador exclusivo B2B, el campo selector de Promotores se establece de forma fija en la cuenta B2B y no permite edición.
   - Si el usuario es de ámbito estándar, el selector omite el promotor B2B para salvaguardar la confidencialidad corporativa.
   - Si el usuario cuenta con perfil no restringido, el selector muestra el catálogo completo.
3. **Selección de Parámetros de Búsqueda:** El usuario define los filtros de interés:
   - Puede filtrar por Estado (`PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`).
   - Puede seleccionar una Gerencia específica o ingresar un código unívoco de solicitud (`YYYY-MM-XXXXX`) o de obra Itemplan (`26-XXXXXXXXXX`).
4. **Ejecución de la Búsqueda:** Al presionar el botón `Consultar` (o pulsar Enter), se activa un indicador de carga visual.
5. **Visualización de Resultados:** La grilla presenta el conjunto de solicitudes paginadas, destacando:
   - Badges visuales de estado y de tipología transaccional (`CREACIÓN OC`, `EDICIÓN OC`, `CERTIFICACIÓN OC`, `ANULACIÓN POS. OC`).
   - Las cuatro columnas de imputación contable: `Línea OPEX`, `CECO`, `Cuenta Contable` y `Área Funcional` (`RN-MAS-024`).
   - Información de identificación contractual: EECC adjudicada, Número de OC SAP, Cesta y Monto acumulado de Mano de Obra en Nuevos Soles (`S/`).
6. **Habilitación de Acciones Contextuales:** Cada fila habilita exclusivamente los iconos de acción pertinentes según su estado y tipo de trámite.

### 5.2 Flujos Alternativos y Excepcionales
* **FA-1: Búsqueda sin Resultados Coincidentes:** Si ningún registro cumple con los filtros ingresados, el sistema oculta los controles de paginación y despliega en el centro de la grilla el mensaje informativo `MSG-MAS-ADM-011` (*"No se encontraron solicitudes de Orden de Compra para los criterios ingresados."*).
* **FA-2: Limpieza Rápida de Filtros:** Al hacer clic en `Limpiar Filtros`, todos los selectores retornan a su valor por defecto (`Todos` o no seleccionado), y se refresca la grilla con el estado inicial.
* **FA-3: Expiración de Sesión de Usuario:** Si el token de sesión caduca durante la interacción, cualquier intento de búsqueda interrumpe la carga y presenta la alerta modal `MSG-MAS-OPE-001` solicitando re-autenticación.

---

## 6. Catálogo de Componentes de Interfaz y Comportamiento UI

### 6.1 Panel de Filtros Superiores (`pnlFiltrosOpex`)
* **`lblTituloBandejaOpex`:** Etiqueta principal con el texto *"Bandeja de Gestión de Órdenes de Compra OPEX"* acompañada del badge corporativo `OPEX`.
* **`cboEstado`:** Selector desplegable. Opciones: `Todos`, `PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`.
* **`cboPromotores`:** Selector desplegable múltiple. Su disponibilidad y contenido varían según la política B2B (`RN-GLO-003`).
* **`cboGerencia`:** Selector de gerencias de red o despliegue asociadas a los proyectos.
* **`txtCodigoSolicitud`:** Cuadro de texto alfanumérico con formato correlativo anual `YYYY-MM-XXXXX` (máximo 15 caracteres).
* **`txtItemplan`:** Cuadro de texto para búsqueda directa por código de obra (longitud estándar de 13 a 16 caracteres).
* **`btnConsultar`:** Botón principal de acción con icono de lupa para activar la búsqueda.
* **`btnLimpiarFiltros`:** Botón secundario para restablecer los valores de entrada.
* **`spnCargandoBandeja`:** Indicador visual de progreso durante la sincronización de datos.

### 6.2 Grilla de Solicitudes (`tblSolicitudesOcOpex`)
* **Columna de Acciones (`lblColAcciones`):** Botones de acción contextuales según la regla de la tupla `(Estado, Tipo Solicitud)`:
  * `icnVerDetalleSolicitud` (Icono Lupa): Abre modal de inspección de obra y desglose de partidas de mano de obra (`HU-MAS-030`).
  * `icnDescargarActaPdf` (Icono PDF): Descarga y visualiza el Acta de Certificación oficial (`HU-MAS-031`).
  * `icnValidarEdicion` (Icono Check Verde): Activo en solicitudes de edición en estado `PENDIENTE` para validar montos devueltos (`HU-MAS-032`).
  * `icnCertificarSolicitud` (Icono Monedas): Activo en solicitudes de certificación en estado `PENDIENTE` para registrar código oficial (`HU-MAS-033`).
  * `icnAnularPosicionOc` (Icono Maletín): Activo en solicitudes de baja de posición para formalizar cancelación (`HU-MAS-034`).
  * `icnSuspenderQuiebre` (Icono Cruz Roja): Activo para derivar obras con déficit presupuestal hacia quiebres OPEX (`HU-MAS-035`).
  * `icnVerEvidenciasAws` (Icono Carpeta): Abre el visor de evidencias fotográficas en almacenamiento cloud (`HU-MAS-036`).
* **Columnas de Identificación y Estado:**
  * `lblColSolicitud`: Código de la solicitud.
  * `lblColFechaCreacion`: Fecha y hora de generación.
  * `lblColItemplan`: Código de Itemplan.
  * `lblColTransaccion`: Badge de tipología de trámite.
  * `lblColEstado`: Badge de color semántico (Amarillo: Pendiente, Verde: Atendido, Rojo: Cancelado, Azul: En Espera).
* **Columnas de Gobernanza y Contratación:**
  * `lblColGerencia`, `lblColPromotor`, `lblColProyecto`, `lblColSubproyecto`, `lblColEECC`, `lblColCesta`, `lblColOc`.
* **Columnas Económicas e Imputación Contable (`RN-MAS-024`):**
  * `lblColImporte`: Monto acumulado de Mano de Obra en formato moneda nacional (`S/ 0,000.00`).
  * `lblColLineaOpex`: Denominación de la Línea OPEX presupuestal asignada.
  * `lblColCeco`: Código del Centro de Costos financiero.
  * `lblColCuenta`: Código de Cuenta Contable imputada.
  * `lblColAreaFuncional`: Código de Área Funcional de destino de gasto.
* **Columnas de Resolución:**
  * `lblColNroCert`: Código de liquidación o certificación contable asignado.
  * `lblColGestor`: Nombre del gestor responsable de la obra.
  * `lblColUsuarioValidador`: Usuario que aprobó la última acción resolutiva.
  * `lblColFechaValidacion`: Fecha y hora de la resolución final.

---

## 7. Reglas de Negocio Aplicables (Glosario SSOT)

* **`RN-MAS-024` (Consistencia Contable de la Combinatoria OPEX):** Toda solicitud OPEX debe contar de forma estricta con una correspondencia activa entre sus cuatro dimensiones financieras: `Línea OPEX`, `CECO`, `Cuenta Contable` y `Área Funcional`. Solicitudes con combinatorias incompletas o no vigentes son resaltadas visualmente y bloqueadas para su emisión hacia SAP ERP.
* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Cada solicitud posee una numeración unívoca correlativa anual bajo la estructura `YYYY-MM-XXXXX` y se encuentra vinculada a un único Itemplan base.
* **`RN-GLO-001` (Registro Inmutable de Auditoría):** Todas las acciones de consulta masiva, visualización y apertura de expedientes contractuales se registran en los diarios de auditoría del sistema con usuario, marca de tiempo y dirección de origen.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La información reflejada en la grilla se obtiene de réplicas de datos sincronizadas para evitar bloqueos y prevenir colisiones operativas entre gestores concurrentes.
* **`RN-GLO-003` (Gobernanza de Acceso RBAC para Promotores B2B):**
  - Los usuarios autorizados exclusivamente para cuentas corporativas B2B tienen restringida su visibilidad a dicho ámbito.
  - Los usuarios corporativos generales no pueden visualizar obras ni solicitudes pertenecientes a clientes B2B.

---

## 8. Matriz de Mensajes y Notificaciones

| Código Oficial | Nivel / Tipo | Canal / Componente | Mensaje Literal de Negocio | Causa Disparadora |
|---|---|---|---|---|
| `MSG-MAS-OPE-001` | Alerta / Error | Notificación Toast | *"Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión."* | Expiración del token de sesión o credenciales inválidas. |
| `MSG-MAS-ADM-011` | Informativo | Grilla de Resultados | *"No se encontraron solicitudes de Orden de Compra para los criterios ingresados."* | Ningún registro coincide con los filtros especificados. |

---

## 9. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Consulta General Conforme con Combinatoria Contable OPEX (Happy Path)
* **Dado que** el Gestor de Despliegue con permisos sobre la bandeja OPEX accede a la consola,
* **Cuando** selecciona el estado `"PENDIENTE"` en `cboEstado` y presiona `btnConsultar`,
* **Entonces** el sistema despliega en `tblSolicitudesOcOpex` las solicitudes coincidentes con sus atributos completos,
* **Y** exhibe en cada fila las columnas de Línea OPEX, CECO, Cuenta Contable y Área Funcional (`RN-MAS-024`),
* **Y** habilita en cada fila los botones de acción contextuales correspondientes a su tipología y estado.

### Escenario 2: Restricción de Visibilidad por Rol B2B Exclusivo
* **Dado que** el usuario autenticado cuenta con el perfil de acceso exclusivo B2B (`ONLY_B2B`),
* **Cuando** se carga la consola de Bandeja OPEX,
* **Entonces** el selector `cboPromotores` se fija automáticamente en el promotor B2B de forma bloqueada,
* **Y** la grilla muestra exclusivamente solicitudes pertenecientes a dicho promotor, inhibiendo cualquier acceso a obras no B2B (`RN-GLO-003`).

### Escenario 3: Exclusión de Promotor B2B para Usuarios Corporativos Estándar
* **Dado que** el usuario autenticado cuenta con el perfil estándar corporativo (`ALL_EXCEPT_B2B`),
* **Cuando** despliega el selector `cboPromotores`,
* **Entonces** la opción del promotor B2B no está presente en la lista,
* **Y** ninguna solicitud vinculada a dicho promotor es devuelta en las consultas del sistema.

### Escenario 4: Búsqueda Específica por Código de Solicitud o Itemplan
* **Dado que** el operador ingresa el código de Itemplan `"26-4220000002"` en `txtItemplan`,
* **Cuando** pulsa el botón `btnConsultar`,
* **Entonces** la grilla filtra de inmediato desplegando la solicitud asociada a dicha obra,
* **Y** presenta su número de OC, Cesta y combinatoria contable asignada.

---

## 10. Dependencias e Impacto Cross-Domain

* **Pre-requisitos Funcionales:**
  * `HU-MAS-016`: Cesta y Asignación de Presupuesto Inicial en Obras.
  * `HU-MAS-012`: Bandeja de Validación Técnica de Obras en Más Despliegue.
* **Historias Hijas Sucesoras Habilitadas:**
  * `HU-MAS-030`: Auditoría e Inspección Modal de Detalle de Obra y Partidas de Mano de Obra en OC OPEX.
  * `HU-MAS-031`: Generación, Consulta y Descarga de Acta de Certificación OPEX en PDF con Firmas Digitales.
  * `HU-MAS-032`: Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera.
  * `HU-MAS-033`: Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable.
  * `HU-MAS-034`: Validación y Confirmación de Anulación de Posición de Orden de Compra OPEX.
  * `HU-MAS-035`: Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres OPEX.

