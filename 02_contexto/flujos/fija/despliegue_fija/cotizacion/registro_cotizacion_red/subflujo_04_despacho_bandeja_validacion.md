---
flow_id: "FL-FIJ-SUB-040-04-DESPACHO-VALIDACION"
name: "Sub-Flujo de Despacho Formal a la Bandeja de Validación"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 114
permission_parent_id: 230
module_id: 2
route: "/sendCoti"
legacy_controller: "cf_cotizacion/C_registrar_cotizacion"
legacy_view: "vf_cotizacion/v_registrar_cotizacion"
legacy_model: "mf_cotizacion/m_registrar_cotizacion"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
child_stories:
  - "HU-FIJ-040-04"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC / CONTRATA)"
  - "SISTEMA ORQUESTADOR / HUBLEAN CORE"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-01"
  - "RN-COT-05"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion"]
  child_stories:
    - "HU-FIJ-040-04"
legacy_trace:
  route: "/sendCoti"
  controller: "C_registrar_cotizacion"
  method: "index"
  permission_db_id: 114
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_registrar_cotizacion"]
---

# Sub-Flujo de Despacho Formal a la Bandeja de Validación (`/sendCoti`)

> **Identificador del Flujo:** `FL-FIJ-SUB-040-04-DESPACHO-VALIDACION`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_registrar_cotizacion.php`  
> **Permiso ID:** `114` (`REGISTRO DE COTIZACION RED`, Padre: `230` - `Cotización`, Módulo: `2`) | **Ruta:** `/sendCoti`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-registro_cotizacion_red.md`](../cotizacion-registro_cotizacion_red.md)  
> **Historias Hijas:** `HU-FIJ-040-04`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-COT-01`, `RN-COT-05`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el cierre formal de la etapa de captura y el despacho vinculante del expediente de cotización hacia la bandeja de validación gerencial de Telefónica (`/validaCoti`). Este subproceso evalúa el cumplimiento de las condiciones bloqueantes previas (situación operativa `CON EVIDENCIA` y total presupuestal mayor a cero), verifica la asignación territorial técnica (Central/Zonal/EECC), solicita confirmación Poka-Yoke al operador, transiciona el estado de la cotización en base de datos a `3` (`PDT DE APROBACION`), retira los controles de edición en la consola de registro (`/reCoti`) y asienta la bitácora inmutable de auditoría para su inmediata fiscalización en validación.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Empresa Colaboradora (EECC) | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Disparo de Despacho Formal (`ENVIAR`)** | **A / R** (si tiene custodia) | **A / R** (si tiene custodia) | **C** (Evalúa estado `CON EVIDENCIA` y `responsable`) |
| **2. Verificación y Asignación de Central** | **C** | **A / R** | **S** (Abre `#modalSelectEECC` si `idCentral` está vacío) |
| **3. Confirmación Poka-Yoke de Despacho** | **A / R** | **A / R** | **S** (Despliega advertencia de espera de validación) |
| **4. Transición Transaccional a PDT DE APROBACION** | I | I | **S** (Ejecuta actualización atómica de estado a 3 y fechas) |
| **5. Registro de Pistas de Auditoría (`log_cotizacion`)** | I | I | **S** (Inserta acción 1: `"Se envio la cotizacion para revision."`) |
| **6. Salida de Consola y Disponibilización en Validación** | I | I | **S** (Bloquea edición en `/reCoti` y publica en `/validaCoti`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida:** Sesión activa con Permiso DB `114` (`REGISTRO DE COTIZACION RED`).
2. **Custodia Operativa Coincidente:** El actor en sesión debe ser el responsable activo del expediente (`responsable == row->responsable`), ya sea Gestor TDP (`responsable = 1`) o Contrata EECC (`responsable = 2`).
3. **Evidencia Técnica Obligatoria (`RN-COT-01` / `RN-COT-05`):** La cotización debe registrar estado `2` (`CON EVIDENCIA`) con archivo de sustento PDF cargado en el repositorio normativo. En estado `1` (`SIN EVIDENCIA`) el botón de envío no se renderiza.
4. **Presupuesto Económico Válido:** Los montos de Mano de Obra (`monto`) y Materiales (`monto_mat`) deben encontrarse persistidos y el total ser estrictamente mayor a 0.00.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Verificación de Asignación Territorial y Disparo
1. En la consola de registro (`/reCoti`), cuando un expediente cuenta con evidencia cargada (`rEstado == 2`) y coincide con el actor en custodia, la grilla despliega en la columna de acciones el control de despacho formal (`btnEnviarCoti` con icono de verificación circular `circle-check-128.png`).
2. El operador (Contrata o Gestor TDP) pulsa el control de envío.
3. El sistema lee el atributo de asignación de central de la obra (`data-idCen`):
   - **Bifurcación A (Obra sin Central Asignada - `idCentral == ''`):**
     1. El sistema intercepta el despacho y despliega de manera forzosa el modal `#modalSelectEECC`.
     2. Inicializa los selectores `#selectCentral = 0`, `#selectZonal` y `#selectEmpresaColab`, y asigna la bandera operativa `data-from = 1` al botón `#btnSaveCentral`.
     3. El operador selecciona la Central técnica en `#selectCentral`, lo que dispara la consulta en cascada (`getZonalPO`) poblando automáticamente la Zonal (`#selectZonal`) y la Empresa Colaboradora (`#selectEmpresaColab`).
     4. Al pulsar `#btnSaveCentral`, el sistema valida que se haya seleccionado una central distinta de 0; en caso omiso, emite alerta `"Debe seleccionar una Central"`.
     5. Con valores conformes, transmite la actualización hacia `/updCentral` (`actualizarCentral()`), actualizando `planobra.idCentral`, `planobra.idZonal` y `planobra.idEmpresaColab`, asienta en bitácora la acción `3` (*"Central actualizada. Central: X, Zonal: Y, EECC: Z"*), cierra el modal y, al detectar `data-from == 1`, enlaza automáticamente hacia la fase de confirmación de despacho (`sentCotiToValida`).
   - **Bifurcación B (Obra con Central ya Asignada - `idCentral != ''`):**
     1. El sistema omite la ventana de asignación territorial y procede de forma directa a la fase de confirmación.

### 3.2 Confirmación Poka-Yoke de Despacho
1. El sistema presenta una ventana modal de advertencia preventiva (SweetAlert) con el mensaje vinculante:
   - **Título:** *«¿Está seguro de enviar la Cotizacion?»*
   - **Cuerpo:** *«Recuerde que luego tendra que esperar la aprobacion de esta!»*
   - **Tipo:** `warning`
   - **Opciones:** Botón afirmativo *«Si, enviar!»* (`btn btn-primary`) y botón de cancelación *«Cancelar»* (`btn btn-secondary`).
2. Si el operador cancela, el flujo concluye sin afectación alguna sobre el registro de la obra.

### 3.3 Procesamiento Transaccional en Servidor (`/sendCoti`)
1. Al confirmar el operador (*«Si, enviar!»*), el sistema transmite la solicitud de despacho al servicio `/sendCoti` (`enviarCotizacion`), enviando `{itemplan: itemplan}`.
2. El controlador backend delega la operación al modelo especializado de cotización:
   - Apertura el bloque transaccional atómico de base de datos.
   - Prepara el vector de datos de actualización (`$dataimg`):
     - `usuario_envio_cotizacion`: Asigna el identificador del usuario en sesión (`userSession`).
     - `fecha_envio_cotizacion`: Asigna la marca temporal exacta del sistema (`date("Y-m-d H:i:s")`).
     - `estado`: Transiciona el valor numérico a **`3`** (`PDT DE APROBACION` / Cotización formalmente remitida).
   - Ejecuta la sentencia de actualización relacional en `planobra_cotizacion` donde `itemplan = $itemplan`.
   - Verifica la consistencia del estado de la transacción. Ante cualquier inconsistencia relacional, revierte la operación y propaga la excepción funcional (*"Hubo un error al actualizar el estadoplan."*).
   - Consolida y persiste exitosamente la transacción relacional.
3. El controlador asienta inmediatamente la bitácora inmutable en la tabla `log_cotizacion`:
   - `idPersona`: Identificador de sesión del usuario actuante (`idPersonaSession`).
   - `itemplan`: Código único de la obra despachada.
   - `accion`: Tipo de evento de negocio `1` (Despacho a Validación).
   - `comentario`: Glosa literal de trazabilidad: `\"Se envio la cotizacion para revision.\"`.
4. El backend regenera la grilla HTML completa del módulo (`getHtmlCotizacionRed()`) y retorna la respuesta estructurada:
   - Estado de salida exitoso (`error = 0`).
   - Mensaje de confirmación: `"Se actualizo correctamente!"`.
   - Bloque HTML actualizado de la grilla de cotizaciones.

### 3.4 Conmutación Visual y Salida hacia Validación
1. El frontend recibe la confirmación exitosa:
   - Reemplaza el contenedor de la grilla (`#contTabla`) con la estructura HTML regenerada.
   - Reinicializa el componente DataTables (`#data-table`).
   - Despliega notificación flotante de confirmación: *«Operación Éxitosa. Se actualizo correctamente!»*.
2. **Efecto de Cierre en Bandeja de Registro (`/reCoti`):**
   - Al registrar ahora `estado == 3` (`PDT DE APROBACION`), la fila del expediente deja de renderizar el botón de envío y los controles de edición de partidas.
   - El expediente queda protegido contra modificaciones tanto para la Contrata como para el Gestor TDP.
3. **Efecto en Bandeja de Validación (`/validaCoti`):**
   - El expediente ingresa de forma automática y vinculante a la consola del Validador de Cotizaciones TDP (`C_valida_cotizacion.php`), listo para su análisis técnico-económico, aprobación (`estado = 4`), devolución a subsanación (`estado = 5`) o rechazo definitivo (`estado = 6`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Despacho a Validación]) --> EvaluarCustodia{"¿Custodia y Estado CON EVIDENCIA Validados?"}
    
    EvaluarCustodia -- "No" --> InhabilitarBoton["Mantener Controles Inactivos o Deshabilitados"]
    InhabilitarBoton --> FinInvalido([🔴 Fin: Despacho No Disponible])
    
    EvaluarCustodia -- "Sí" --> ClicEnviar["Operador Pulsa Botón ENVIAR en Grilla"]
    
    ClicEnviar --> EvaluarCentral{"¿Obra Posee Central Técnica Asignada?"}
    
    EvaluarCentral -- "No (idCentral Vacío)" --> AbrirModalCentral["Desplegar Modal de Asignación Territorial"]
    AbrirModalCentral --> SeleccionarCentral["Operador Selecciona Central y Dispara Cascada Zonal/EECC"]
    SeleccionarCentral --> GuardarCentral["Confirmar Asignación en Base de Datos"]
    GuardarCentral --> ConfirmacionPokaYoke
    
    EvaluarCentral -- "Sí (idCentral Configurado)" --> ConfirmacionPokaYoke{"Confirmación Preventiva Poka-Yoke: ¿Enviar Cotización?"}
    
    ConfirmacionPokaYoke -- "Cancelar" --> CancelarEnvio["Abortar Envío y Mantener Expediente Sin Cambios"]
    CancelarEnvio --> FinInvalido
    
    ConfirmacionPokaYoke -- "Sí, enviar!" --> EjecutarDespacho["Procesar Despacho Formal a Validación"]
    
    EjecutarDespacho --> IniciarTransaccion["Apertura Bloque Transaccional de Cotización"]
    IniciarTransaccion --> TransicionarEstado["Actualizar planobra_cotizacion: estado = 3, usuario y fecha de envío"]
    TransicionarEstado --> ConfirmarTransaccion["Confirmar Persistencia Atómica de Datos"]
    
    ConfirmarTransaccion --> AsentarBitacora["Registrar Asiento de Auditoría en log_cotizacion: Acción 1"]
    AsentarBitacora --> ActualizarConsola["Regenerar Grilla y Notificar Éxito en Pantalla"]
    
    ActualizarConsola --> BloquearEdicion["Bloquear Edición en Consola de Registro"]
    BloquearEdicion --> PublicarValidacion["Habilitar Expediente en Bandeja de Validación"]
    PublicarValidacion --> FinExito([🔴 Fin: Expediente en Revisión Gerencial])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador en Custodia (EECC / TDP)
    participant UI as Consola Web (/reCoti)
    participant ModalCen as Modal Asignación Central (#modalSelectEECC)
    participant Backend as Controlador C_registrar_cotizacion
    participant DB as Modelo m_registrar_cotizacion
    participant Bitacora as Modelo m_log_cotizacion
    participant BandejaVal as Bandeja Validación Gerencial (/validaCoti)

    Operador->>UI: Clic en botón ENVIAR (fila en estado 2: CON EVIDENCIA)
    alt Obra Sin Central Asignada (idCentral vacío)
        UI->>ModalCen: Apertura forzosa de modal de gobernanza territorial
        Operador->>ModalCen: Selecciona Central (dispara cascada getZonalPO)
        Operador->>ModalCen: Clic en Guardar (btnSaveCentral)
        ModalCen->>Backend: Petición de actualización territorial (updCentral)
        Backend->>DB: Actualiza Central, Zonal y EECC de la obra
        Backend->>Bitacora: Registra acción 3 (Central actualizada)
        Backend-->>ModalCen: Retorna confirmación de asignación
        ModalCen-->>UI: Cierra modal y activa automáticamente confirmación de despacho
    end

    UI->>Operador: Despliega advertencia Poka-Yoke: "¿Está seguro de enviar la Cotizacion?"
    Operador->>UI: Confirma pulsando "Si, enviar!"
    UI->>Backend: Transmite petición de despacho formal a /sendCoti con itemplan
    Backend->>DB: Apertura transacción atómica de cotización
    Backend->>DB: Actualiza estado = 3 (PDT DE APROBACION), usuario y fecha de envío
    DB-->>Backend: Confirma persistencia atómica de datos
    Backend->>Bitacora: Registra acción 1 ("Se envio la cotizacion para revision.")
    Backend->>Backend: Regenera grilla de cotizaciones
    Backend-->>UI: Retorna confirmación con estado de éxito y grilla actualizada
    UI->>UI: Refresca contenedor de grilla, reinicializa DataTables y emite notificación
    UI-->>Operador: Muestra alerta de éxito y bloquea controles de edición en fila
    Backend->>BandejaVal: Expediente disponible con estado 3 (PDT DE APROBACION) para dictamen
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/sendCoti` | Solicitud formal de despacho de cotización con `{itemplan}` |
| **Controlador Orquestador** | PHP CodeIgniter | `C_registrar_cotizacion -> enviarCotizacion` | Recepción de solicitud, validación de sesión y delegación a modelos |
| **Modelo de Cotización** | Transacción Relacional DML | `m_registrar_cotizacion -> enviarCotizacion` | Actualización de `planobra_cotizacion` (`estado = 3`, `usuario_envio`, `fecha_envio`) |
| **Modelo de Auditoría** | Inserción Relacional | `m_log_cotizacion -> insertLog` | Registro del evento de negocio tipo `1` (*"Se envio la cotizacion para revision."*) |
| **Gobernanza Territorial** | Petición Asíncrona POST | `/updCentral` | Actualización de Central, Zonal y EECC si la obra carecía de asignación previa |
| **Bandeja Destino** | Módulo Consumidor | `/validaCoti` | Recepción del expediente en estado `PDT DE APROBACION` para fiscalización gerencial |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad o Pérdida de Sesión** | `MSG-FIJ-001` | Sesión inactiva al ejecutar el despacho | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de autenticación del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 114 | Seguridad y Accesos TI | Inhabilita controles y restringe la visualización | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` |
| **Central Técnica No Seleccionada** | `MSG-FIJ-093` | Operador presiona Guardar con Central en `0` en `#modalSelectEECC` | Operaciones Fija | Intercepta guardado y exige selección obligatoria | `"Debe seleccionar una Central"` |
| **Fallo en Carga de Cascada Zonal/EECC** | `MSG-FIJ-094` | Error de consulta al cargar zonal y contrata por central | Soporte Técnico / Base de Datos | Emite alerta preventiva y mantiene modal abierto | `"Hubo problemas al filtrar los datos!"` |
| **Intento de Despacho Sin Evidencia** | `MSG-FIJ-096` | Expediente en estado diferente de `CON EVIDENCIA` (estado != 2) | Validación Funcional | Mantiene botón inactivo y bloquea la operación | `"La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada."` |
| **Fallo Transaccional en Base de Datos** | `MSG-FIJ-097` | Fallo de escritura relacional al actualizar estado | Soporte Técnico / Base de Datos | Ejecuta reversión relacional y emite alerta de error | `"Error Interno"` / `"Hubo un error al actualizar el estadoplan."` |
| **Despacho Exitoso a Validación** | `MSG-FIJ-098` | Expediente remitido formalmente a validación gerencial | Gestión de Operaciones | Notifica éxito, refresca grilla y transfiere obra a validación | `"Operación Éxitosa. Se actualizo correctamente!"` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** El despacho requiere sesión autenticada con Permiso DB `114` en el módulo paquetizado.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo despacho asienta de forma inmutable el evento tipo `1` en `log_cotizacion` asociando usuario actuante, obra y fecha.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** El expediente concluye su ciclo en registro y transiciona al estado formal `3` (`PDT DE APROBACION`).
- **`RN-FIJ-002` (Control de Presupuesto y Validación TDP):** Exige que toda propuesta con sustento económico ingrese a la bandeja de validación gerencial antes de cualquier aprobación de gasto.
- **`RN-COT-01` (Inicialización y Valores por Defecto):** Exige estado operativo `2` (`CON EVIDENCIA`) y monto mayor a cero como compuerta excluyente.
- **`RN-COT-05` (Despacho Mandatorio a Validación):** Norma la obligatoriedad del despacho formal para transferir la custodia a la mesa de fiscalización de Telefónica.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 4: Despacho Formal a la Bandeja de Validación [HU-FIJ-040-04]
* **Propósito Operativo:** Formalizar la remisión vinculante de la cotización completa y sustentada hacia la bandeja de validación gerencial de Integratel TDP.
* **Criterios de Entrada:** Cotización en estado operativo `2` (`CON EVIDENCIA`), sumatoria económica mayor a cero y actor en custodia activa.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Verificación Territorial Previa:** Si la obra carece de Central (`idCentral == ''`), exige asignación obligatoria mediante modal `#modalSelectEECC` antes de permitir el envío.
  - **Eje 2: Confirmación Poka-Yoke:** Despliega advertencia explícita sobre el bloqueo de edición y espera de aprobación gerencial.
  - **Eje 3: Transición Transaccional Atómica:** Modifica `planobra_cotizacion` fijando `estado = 3`, `usuario_envio_cotizacion` y `fecha_envio_cotizacion`.
  - **Eje 4: Asiento Inmutable de Auditoría:** Registra en `log_cotizacion` la acción `1` (*"Se envio la cotizacion para revision."*).
  - **Eje 5: Permutación y Salida de Consola:** Refresca la grilla `/reCoti`, retira controles de edición y publica el expediente en `/validaCoti`.
* **Resultado y Efecto de Negocio:** Cierre definitivo de la captura de propuesta y apertura de la fiscalización técnica gerencial.
* 📌 **Traza Legacy de Verificación:** Controlador `C_registrar_cotizacion.php` (`enviarCotizacion()`), modelo `m_registrar_cotizacion.php` (`enviarCotizacion()`), vista `v_registrar_cotizacion.php` (`sentCotiToValida()`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Validación de Cotizaciones (`/validaCoti`):** Recibe el expediente en estado `PDT DE APROBACION` para revisión de baremos, descarga de sustento PDF y emisión de dictamen (Aprobar / Devolver / Rechazar).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Despacho Exitoso con Central Ya Asignada
* **Dado que** una obra registra estado operativo `CON EVIDENCIA` (estado `2`), montos mayores a cero y cuenta con Central técnica asignada,
* **Cuando** el operador en custodia pulsa el botón `ENVIAR` y confirma en la ventana preventiva *«Si, enviar!»*,
* **Entonces** el sistema actualiza en base de datos `estado = 3`, registra usuario y fecha de envío, inserta la acción `1` en la bitácora de auditoría, retira los controles de edición en `/reCoti` y publica el expediente en la bandeja de validación gerencial `/validaCoti`.

#### Escenario 2: Despacho con Obra Sin Central Asignada
* **Dado que** una obra registra estado operativo `CON EVIDENCIA` pero carece de Central técnica (`idCentral` vacío),
* **Cuando** el operador pulsa el botón `ENVIAR`,
* **Entonces** el sistema abre de manera obligatoria el modal `#modalSelectEECC`, exigiendo seleccionar Central, Zonal y Contrata antes de permitir el despacho, y tras guardar la configuración territorial procede automáticamente a la confirmación y despacho hacia validación.

#### Escenario 3: Bloqueo Preventivo en Expediente Sin Evidencia
* **Dado que** una cotización permanece en estado `SIN EVIDENCIA` (estado `1`),
* **Cuando** el operador visualiza la grilla `/reCoti`,
* **Entonces** el sistema no despliega el botón de envío formal, impidiendo el despacho prematuro de expedientes sin respaldo técnico.
