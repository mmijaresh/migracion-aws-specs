---
id: HU-MAS-010
title: Atención Masiva de Solicitudes de Orden de Compra por GETEC
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-009
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-003
  - RN-MAS-023
  - RN-MAS-024
status: DoR_Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas
## Requerimiento: Atención Masiva de Solicitudes de Orden de Compra por GETEC (HU-MAS-010)

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto / Bounded Context:** `mas_despliegue` (Plan Obra 2.1 / HubLean / +Despliegue)  
> **Fecha de Traspaso:** 2026-09-21  
> **Macroproceso Origen:** `HL-115: Atención de solicitud de Orden de Compra` (Matriz de Operaciones y Procesos)  
> **Controlador Legacy de Referencia:** `C_registro_oc_solicitud_masivo.php` / `M_registro_oc_solicitud_masivo.php`  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada explícitamente en el audio de requerimiento, captura de pantalla As-Is y análisis técnico de la función legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros de configuración o desacoplamientos asíncronos que el equipo de arquitectura debe ratificar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-010`  
  *(✅ Identificado en secuencia posterior a HU-MAS-009 y mapeado al macroproceso `HL-115: Atención de solicitud de Orden de Compra`).*
- **Título de la Historia:** Atención Masiva de Solicitudes de Orden de Compra por GETEC  
  *(✅ Entregado: "Atención de orden de compra por parte de GETEC con el perfil de planestrategia_controlador").*
- **Sistema Origen (Legacy):** Plan de Obras 2.1 / HubLean (+Despliegue) - Módulo: `Actualización Masiva de Creación OC` (`C_registro_oc_solicitud_masivo`).  
  *(✅ Entregado en análisis técnico y captura As-Is).*
- **Módulo Funcional:** `Módulo Administrativo / Orden de Compra / Atención Masiva de Creación OC`  
  *(✅ Módulo oficial indicado en el audio).*
- **Rol de Usuario (Como):** Usuario de Gestión Económica (`GETEC`) con perfil de Plan Estratégico y Control (`planestrategia_controlador` / `ROLE_GETEC`).  
  *(✅ Entregado explícitamente en el audio).*
- **Acción / Necesidad (Quiero):** Exportar el formato de solicitudes de compra pendientes, cargar de forma masiva el archivo Excel con las Órdenes de Compra y Cestas generadas en SAP ERP, pre-validar las filas con tolerancia de costos y unicidad de OC, y confirmar la asignación masiva de compras.  
  *(✅ Entregado detalladamente en audio y especificación legacy).*
- **Valor / Beneficio (Para):** Sincronizar masiva y atómicamente los compromisos financieros de SAP en HubLean, evitar discrepancias cambiarias o de digitación, transicionar las obras del estado `PDT. OC` a **`EN OBRA`**, aprobar las posiciones de compra de mano de obra y habilitar inmediatamente a las Empresas Colaboradoras para la ejecución física y liquidación en campo.  
  *(✅ Entregado: Justificación de workflow y trazabilidad financiera).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Tras la validación de cotización de una obra individual (`HU-MAS-009`), HubLean genera una solicitud de creación de Orden de Compra en estado `PENDIENTE` y el Itemplan queda en estado `PDT. OC`. Los operadores de GETEC tramitan las solicitudes en SAP ERP emitiendo los números de Cesta y Orden de Compra. Mediante este módulo, GETEC sincroniza masivamente las respuestas contables en HubLean para autorizar el inicio de trabajos.
- **Flujo Operativo Paso a Paso (✅ Entregado):**
  1. **Navegación al Módulo:** El usuario de GETEC con perfil `planestrategia_controlador` inicia sesión, ingresa al `Módulo Administrativo`, selecciona `Orden de Compra` y accede a la opción correspondiente a la naturaleza presupuestal de las obras a atender (`CAPEX` u `OPEX` - pantalla `ACTUALIZACION MASIVA DE CREACION OC`).
  2. **Descarga de Plantilla de Solicitudes:** El usuario pulsa el botón `1) Exportar Formato`. El sistema genera y descarga el archivo Excel `solicitud_oc.xlsx`, conteniendo las columnas de estructura requerida.
  3. **Tramitación Externa en SAP:** El operador gestiona en SAP ERP la generación de la Cesta y número de Orden de Compra para los códigos de solicitud, completando las columnas del archivo: `CODIGO SOLICITUD`, `CESTA`, `ORDEN DE COMPRA` y `COSTO SAP`.
  4. **Carga y Pre-procesamiento de Archivo:** En la pantalla web, el usuario selecciona el archivo mediante `Seleccionar archivo` (límite máx. 50 MB, formatos admitidos: `.xlsx`, `.xls`) y hace clic en `2) Procesar Obras`.
  5. **Reglas de Validación Fila por Fila (Pre-procesamiento):**
     - **Existencia y Estado de Solicitud:** Valida que el código de solicitud exista, se encuentre en estado **`PENDIENTE`** y esté asociado a un único Itemplan.
     - **Ausencia de Quiebres Presupuestales:** Verifica que la obra vinculada no registre quiebres presupuestales activos no resueltos (`RN-MAS-024`).
     - **Tolerancia de Costo vs Moneda (`RN-MAS-023`):**
       * *Moneda Nacional (`PEN`):* La discrepancia absoluta entre el costo registrado en web y el `COSTO SAP` debe ser menor o igual a 1 unidad ($|\text{Costo Web} - \text{Costo SAP}| \le 1.00$).
       * *Moneda Extranjera (`USD`):* Exime la validación de tolerancia debido a la variación por tipo de cambio contable flotante.
     - **Unicidad de Orden de Compra (`RN-MAS-024`):** Verifica que el número de Orden de Compra no se encuentre previamente asignado a ningún otro Itemplan en el sistema.
     - **Integridad de Campos:** `CESTA`, `ORDEN DE COMPRA` y `COSTO SAP` (numérico decimal $> 0$) no deben estar vacíos.
  6. **Visualización en Grilla Previa:** El sistema renderiza las filas procesadas en una tabla interactiva con columnas: `CODIGO SOLICITUD`, `CESTA`, `ORDEN DE COMPRA`, `COSTO SAP` y `OBSERVACION`. Si la fila cumple todas las validaciones, muestra `OBSERVACION: OK`. Si falla alguna validación, detalla el motivo de rechazo de la fila.
  7. **Confirmación y Asignación Formal:** Una vez revisadas las filas conformes, el usuario pulsa `3) Asignar OC`. El sistema abre el modal de confirmación `MSG-MAS-CNF-004`. Al confirmar:
     - Ejecuta una transacción atómica para procesar las solicitudes válidas.
     - Cambia el estado de las solicitudes de `PENDIENTE` a **`ATENDIDO`**.
     - Asigna el número de Orden de Compra, Cesta y Monto SAP al Itemplan y a su PO de Mano de Obra (`ptr_planta_interna`).
     - Transiciona el estado del Itemplan de `PDT. OC` a **`EN OBRA`**.
     - **Integraciones Asíncronas con Site Inventory:** Si la obra registra código de desmontaje o solicitud de baja de sitio, emite eventos de notificación asíncrona hacia Site Inventory, evitando llamadas síncronas bloqueantes en bucle.
     - Muestra mensaje de éxito `MSG-MAS-SUC-004` con el total de obras atendidas.
- **Paso posterior en la operación (✅ Entregado):**  
  Con el Itemplan en estado `EN OBRA` y su Orden de Compra asignada, la Empresa Colaboradora (`ROLE_EECC`) queda plenamente autorizada para iniciar la ejecución física y proceder con la liquidación de partidas y evidencias fotográficas (`HL-116`).
- **Premisa de Estado Operativo:**  
  Solo se pueden atender solicitudes cuyo Itemplan asociado se encuentre en estado **`PDT. OC`** (`Pendiente de Orden de Compra`). Si la obra ya está en `EN OBRA` o cancelada, la fila se rechaza en la pre-validación.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Pantalla Principal: `ACTUALIZACION MASIVA DE CREACION OC` (`01_actualizacion_masiva_creacion_oc.png`)

| Control / Elemento | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional | Estado / Origen |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera Operativa** | Título H1 / Banner | No (Display) | Rótulo: `ACTUALIZACION MASIVA DE CREACION OC`. | ✅ Dato entregado |
| **Botón VOLVER AL MENU** | Botón de Navegación | No | Redirige al menú principal administrativo. | ✅ Dato entregado |
| **Instrucción Operativa** | Microtexto destacado en rojo | No (Display) | Texto: *"Descargue el Formato de solicitud_oc.xlsx. Llene la columna 'CODIGO SOLICITUD', 'CESTA', 'ORDEN DE COMPRA', 'COSTO SAP' archivo solicitud_oc.xlsx y cárguelo para su proceso"*. | ✅ Dato entregado |
| **Botón 1) Exportar Formato** | Botón de Acción / Descarga | **Sí** | Descarga la plantilla `solicitud_oc.xlsx` con las solicitudes en estado `PENDIENTE`. | ✅ Dato entregado |
| **Seleccionar archivo** | Input File Uploader | **Sí** | Selector de archivo local. Formatos: `.xlsx, .xls`. Tamaño máx: **50 MB**. | ✅ Dato entregado |
| **Botón 2) Procesar Obras** | Botón de Acción | **Sí** | Procesa y pre-valida el contenido del archivo fila por fila, poblando la grilla inferior. | ✅ Dato entregado |
| **Botón 3) Asignar OC** | Botón Primario (Submit) | **Sí** | Ejecuta la transacción de asignación formal de OC, actualiza estados y lanza integraciones. | ✅ Dato entregado |
| **Grilla de Pre-visualización** | DataTable interactivo | No (Display) | Muestra las filas cargadas con columnas: `CODIGO SOLICITUD`, `CESTA`, `ORDEN DE COMPRA`, `COSTO SAP`, `OBSERVACION`. | ✅ Dato entregado |
| **Paginador y Búsqueda** | Controles DataTable | No | Selector de filas por página (15 registros) y buscador rápido en tiempo real. | ✅ Dato entregado |

### 3.2 Estructura del Archivo de Carga (`solicitud_oc.xlsx`)

| Columna Excel | Tipo de Dato | Obligatorio | Validación y Regla de Negocio |
| :--- | :--- | :---: | :--- |
| **`CODIGO SOLICITUD`** | Alfanumérico (ej: `2026-06-02586`) | **Sí** | Debe existir en base de datos y encontrarse estrictamente en estado `PENDIENTE`. |
| **`CESTA`** | Alfanumérico (ej: `CESTA-88412`) | **Sí** | Identificador de cesta presupuestaria emitida en SAP ERP. |
| **`ORDEN DE COMPRA`** | Alfanumérico (ej: `4500918234`) | **Sí** | Número de OC de SAP. Debe ser único y no estar asignado a otra obra (`RN-MAS-024`). |
| **`COSTO SAP`** | Numérico decimal $> 0$ | **Sí** | Monto de compra asignado en SAP. Sujeto a tolerancia $\le 1.00$ para PEN (`RN-MAS-023`). |

> 🚫 **Fuera de Alcance y Deuda Técnica Eliminada:**
> - Eliminación de bypass hardcodeado de Itemplans (`$ipToAvoidValid`). Todas las obras se rigen por reglas de negocio homogéneas.
> - Desacoplamiento de llamadas síncronas REST/SOAP en bucle (`curl` a Site Inventory / Sirope) hacia eventos de integración asíncrona.
> - Liquidación física en campo y certificación contable (`HL-116` a `HL-121`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Trazabilidad |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría Transaccional** | Registro mandatorio de usuario (`ROLE_GETEC`), timestamp, IP y bitácora de actualización masiva de OC. | ✅ Homologada en catálogo global |
| **`RN-GLO-002`** | **Control de Acceso RBAC** | Solo usuarios de Gestión Económica (`ROLE_GETEC`) con perfil `planestrategia_controlador` pueden acceder y procesar. | ✅ Homologada en catálogo global |
| **`RN-MAS-003`** | **Datos Mandatorios para Atención de Creación de OC** | Exige código de solicitud, cesta, orden de compra y monto SAP válidos para transicionar a `ATENDIDO` y `EN OBRA`. | ✅ Homologada en catálogo mas_despliegue |
| **`RN-MAS-023`** | **Tolerancia de Costos y Exención de Moneda Extranjera** | Discrepancia absoluta $\le 1.00$ entre costo web y costo SAP para moneda nacional (`PEN`). Exento para moneda extranjera (`USD`). | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |
| **`RN-MAS-024`** | **Unicidad de Orden de Compra y Control de Quiebres** | La OC no debe existir en otro Itemplan; solicitud debe estar en `PENDIENTE`; obra sin quiebres presupuestales activos. | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-MAS-SUC-004`: *"Se asignaron exitosamente las Órdenes de Compra a {total_atendidas} obras. Las solicitudes han pasado a estado ATENDIDO y las obras a EN OBRA."*
- **Mensajes de Confirmación:**
  - `MSG-MAS-CNF-004`: *"¿Está seguro de que desea asignar la Orden de Compra a las {total_obras} obras válidas procesadas?"*
- **Mensajes de Error y Bloqueo en Grilla:**
  - `MSG-MAS-003`: *"El archivo de carga masiva de OC debe incluir Cód. Solicitud, Cesta, Orden de Compra y Monto SAP válidos."*
  - `MSG-MAS-030`: *"Inconsistencia en Costo SAP: La diferencia absoluta con el costo web supera la tolerancia máxima permitida de 1.00 para moneda nacional."*
  - `MSG-MAS-031`: *"La Orden de Compra {oc} ya se encuentra asignada a otro Itemplan en el sistema o la solicitud no está pendiente."*

---

## 6. Evidencias Visuales (Capturas As-Is)

### Referencia Visual 01: Pantalla Actualización Masiva de Creación OC
* **Archivo local:** [`assets/01_actualizacion_masiva_creacion_oc.png`](assets/01_actualizacion_masiva_creacion_oc.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Vista del formulario de atención masiva de OC mostrando los botones operativos `1) Exportar Formato`, control de selección de archivo con límite de 50 MB, `2) Procesar Obras` y `3) Asignar OC`, sobre la grilla DataTable que presenta las columnas de resultado (`CODIGO SOLICITUD`, `CESTA`, `ORDEN DE COMPRA`, `COSTO SAP`, `OBSERVACION`).

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @atencion_orden_compra
Característica: Atención Masiva de Solicitudes de Orden de Compra por GETEC

  @happy_path @moneda_nacional
  Escenario: Carga y asignación masiva exitosa de Órdenes de Compra en moneda nacional
    Dado que el usuario de GETEC con perfil "planestrategia_controlador" accede al módulo de atención masiva
    Y carga un archivo Excel con solicitudes en estado "PENDIENTE" y costos dentro de la tolerancia de 1.00 PEN
    Cuando presiona el botón "Procesar Obras"
    Entonces el sistema valida la existencia, costos y unicidad de cada Orden de Compra
    Y muestra en la columna "OBSERVACION" el estado "OK" para cada fila válida
    Y al presionar "Asignar OC" y confirmar el modal "MSG-MAS-CNF-004"
    Entonces las solicitudes pasan a "ATENDIDO" y los Itemplans transicionan a "EN OBRA"

  @happy_path @moneda_extranjera
  Escenario: Exención de tolerancia de costo para contratos en Dólares (USD)
    Dado que una solicitud de creación de OC pertenece a una obra contratada en moneda "USD"
    Cuando se procesa el archivo con un "COSTO SAP" que difiere del costo web registrado
    Entonces el sistema exime el control de tolerancia por tipo de cambio flotante
    Y valida la fila como apta mostrando "OK" en la columna "OBSERVACION"

  @regla_bloqueante @tolerancia_costo
  Escenario: Rechazo de fila por discrepancia superior a la tolerancia en moneda nacional
    Dado que una solicitud en moneda "PEN" presenta un "COSTO SAP" con diferencia absoluta mayor a 1.00 respecto al costo web
    Cuando el usuario presiona "Procesar Obras"
    Entonces el sistema rechaza la fila indicando el error "MSG-MAS-030" en la columna "OBSERVACION"
    Y bloquea la asignación de dicha solicitud al confirmar la carga

  @regla_bloqueante @orden_compra_duplicada
  Escenario: Bloqueo de fila por Orden de Compra previamente asignada a otro Itemplan
    Dado que el archivo contiene un número de Orden de Compra que ya fue asignado a otra obra en el sistema
    Cuando el usuario presiona "Procesar Obras"
    Entonces el sistema marca la fila con el mensaje de error "MSG-MAS-031"
    Y previene la asignación duplicada de la Orden de Compra
```

---

## 8. Referencias Documentales y Trazabilidad

- **Macroproceso en Matriz Operacional:** `HL-115: Atención de solicitud de Orden de Compra` en [`02_contexto/matriz_procesos_operaciones.csv`](../../02_contexto/matriz_procesos_operaciones.csv)
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_mas_despliegue.csv`](../../02_contexto/matrices/matriz_mas_despliegue.csv) (Fila asignada: `HU-MAS-010`)
- **Flujo Oficial de Referencia:** [`02_contexto/flujos/mas_despliegue/obras_despliegue.md`](../../02_contexto/flujos/mas_despliegue/obras_despliegue.md) (`FLUJO-MAS-DESPLIEGUE` - Sección 9.5)
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/mas_despliegue.md`](../../01_glosario/reglas_negocio/mas_despliegue.md)
- **Glosario y Mensajes del Dominio:** [`01_glosario/dominios/mas_despliegue.md`](../../01_glosario/dominios/mas_despliegue.md)
- **Controlador Legacy Analizado:** `C_registro_oc_solicitud_masivo.php` / `M_registro_oc_solicitud_masivo.php`
