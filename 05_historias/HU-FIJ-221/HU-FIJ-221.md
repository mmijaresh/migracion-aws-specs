---
id: "HU-FIJ-221"
title: "Evaluación Transaccional de Solicitud VR, Gestión de Exceso con Evidencia S3 y Cierre Estandarizado TO BE"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-220"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-076"
  - "RN-FIJ-077"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Standalone Components / MatDialog / Reactive Forms / Tailwind CSS)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / Virtual Threads / JPA)"
  database: "Amazon Aurora PostgreSQL 16 (Serverless v2)"
  object_storage: "Amazon S3 (Evidencias Excel <= 40 MB)"
last_updated: "2026-12-02"
---

# HU-FIJ-221 — Evaluación Transaccional de Solicitud VR, Gestión de Exceso con Evidencia S3 y Cierre Estandarizado TO BE

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor Oficial |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-221` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-GETSOLICITUDVR` |
| **Ruta del Flujo** | [gestion_vr-solicitud_gestion_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md) |
| **Historia Precedente** | `HU-FIJ-220` (Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo) |
| **Historia Consecuente** | `HU-FIJ-290` / `HU-FIJ-215` (Bandeja Solicitud VR y Bandeja de Excesos) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Alta |

### Narrativa de la Historia de Usuario
**COMO** Ingeniero Residente o Gestor de Materiales de la Empresa Colaboradora (EECC),  
**QUIERO** presionar el botón principal "Aceptar" al pie de la grilla de materiales configurada para evaluar transaccionalmente el tope presupuestal de la orden de trabajo (PTR), derivando a tres escenarios operativos excluyentes con mensajes saneados y profesionales:
1. **Escenario A (Solicitud de Exceso Pendiente de Aprobación):** Bloqueo informativo preventivo si la orden ya posee una solicitud de ampliación de costo en trámite.
2. **Escenario B (No se puede procesar la solicitud - Exceso):** Despliegue del diálogo modal de ampliación de costo con desglose económico, adjuntando obligatoriamente el sustento en archivo Excel (hasta 40 MB en Amazon S3) y la justificación técnica.
3. **Escenario C (¿Está seguro de realizar esta acción?):** Modal de confirmación estándar con cabecera roja cuando la variación no supera el presupuesto cotizado.  
Culminando en ambos casos exitosos en la entrega del código único correlativo de solicitud y el reseteo automático integral del formulario TO BE,  
**PARA** salvaguardar la gobernanza presupuestal sobre el monto cotizado de obra, impedir dobles trámites concurrentes de sobrecosto y garantizar una experiencia de usuario estandarizada, profesional y libre de errores ortográficos heredados del sistema legacy.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Botón principal de confirmación `btnAceptar` al pie de la grilla de materiales configurada (`HU-FIJ-220`).
  - Evaluación transaccional en el backend comparando la sumatoria de materiales frente al monto cotizado inicial aprobado en la orden.
  - **Escenario A (Bloqueo Informativo):** Detección de solicitudes de exceso previas pendientes de aprobación (`RN-FIJ-076`), interrumpiendo el registro mediante el modal `mdlMensajeInformativo` con notificación `MSG-FIJ-647` y botón `"OK"` (`#3085d6`).
  - **Escenario B (Exceso Presupuestal / Ampliación de Costo):** Despliegue del diálogo `mdlExcesoPresupuestal` con desglose financiero estructurado en 6 líneas, control de carga de archivo `fupEvidenciaExcel` (`.xlsx`, `.xls` hasta 40 MB en Amazon S3 según `RN-FIJ-077`), área de justificación `txtComentarioExceso` y botón de confirmación `"¡Sí, generar solicitud!"`.
  - **Escenario C (Confirmación Estándar sin Exceso):** Modal `mdlConfirmacionEstandar` con franja superior en rojo sólido (`#ff0000`), título destacado `"¿Está seguro de realizar esta acción?"`, subtítulo `"Al aceptar, se registrará el formulario."`, botón secundario `"Cerrar"` y primario azul marino `"Aceptar"`.
  - Persistencia transaccional en base de datos (`solicitud_vale_reserva`, `solicitud_exceso_obra`).
  - Diálogo unificado de entrega de código correlativo `mdlCodigoSolicitud` que exhibe `"Código de Solicitud: [NRO]"`.
  - Limpieza y reseteo total automático de cabecera y grilla de materiales al presionar `"Aceptar"` en el modal final (`resetForm()`).
- **Fuera del Alcance:**
  - Consulta de ItemPlan y autocompletado logístico (cubiertos en `HU-FIJ-219`).
  - Configuración de movimientos en la grilla y modal Kit Material (cubiertos en `HU-FIJ-220`).
  - Aprobación de la ampliación de costo por parte del Gestor TDP (cubierta en la Bandeja de Excesos).
  - Validación o despacho de materiales en almacén (cubierto en `HU-FIJ-215` / `HU-FIJ-216` y `HU-FIJ-290`).

### Flujo Operativo Funcional

```mermaid
flowchart TD
    Start(["🟢 Grilla Configurada (HU-FIJ-220)"]) --> ClickAceptar["Contrata presiona botón 'Aceptar' al pie de la grilla"]
    ClickAceptar --> EvalBackend["Evaluación Transaccional en Backend"]
    
    EvalBackend --> CheckExcesoPrevio{"¿Tiene Solicitud de Exceso<br/>pendiente de aprobación?<br/>(RN-FIJ-076)"}
    
    CheckExcesoPrevio -- Sí --> ModalBloqueo["Desplegar mdlMensajeInformativo (Escenario A)<br/>MSG-FIJ-647: No se pueden aplicar los cambios..."]
    ModalBloqueo --> ClickOkBloqueo["Usuario presiona 'OK'"]
    ClickOkBloqueo --> RetornoGrilla["Cerrar modal y mantener grilla activa sin persistir"]
    
    CheckExcesoPrevio -- No --> CheckPresupuesto{"¿Nuevo Monto Materiales ><br/>Monto Cotizado Inicial?<br/>(RN-FIJ-077)"}
    
    CheckPresupuesto -- Sí (Supera Presupuesto) --> ModalExceso["Desplegar mdlExcesoPresupuestal (Escenario B)<br/>Mostrar desglose económico y cálculo de exceso"]
    ModalExceso --> UserDecisionExceso{"Acción en Modal Exceso"}
    
    UserDecisionExceso -- Clic en 'Cancelar' --> RetornoGrilla
    
    UserDecisionExceso -- Clic en '¡Sí, generar solicitud!' --> ValidateInputs{"¿Adjuntó Excel (.xlsx/.xls <= 40 MB)<br/>y comentario técnico?"}
    ValidateInputs -- No --> ErrorValidacion["🔴 Alerta reactiva: Archivo y comentario obligatorios"]
    ErrorValidacion --> ModalExceso
    
    ValidateInputs -- Sí --> UploadS3["Subir evidencia a Amazon S3<br/>Registrar Solicitud de Exceso en base de datos"]
    UploadS3 --> ShowCodigoB["Desplegar modal unificado con Código de Solicitud"]
    
    CheckPresupuesto -- No (Dentro de Presupuesto) --> ModalEstandar["Desplegar mdlConfirmacionEstandar (Escenario C)<br/>Cabecera roja: ¿Está seguro de realizar esta acción?"]
    ModalEstandar --> UserDecisionEstandar{"Acción en Confirmación"}
    
    UserDecisionEstandar -- Clic en 'Cerrar' --> RetornoGrilla
    
    UserDecisionEstandar -- Clic en 'Aceptar' --> PersistEstandar["Persistir solicitud en solicitud_vale_reserva<br/>Generar código correlativo oficial"]
    PersistEstandar --> ShowCodigoC["Desplegar modal unificado con Código de Solicitud"]
    
    ShowCodigoB --> ResetForm["Usuario presiona 'Aceptar'<br/>Ejecutar resetForm() integral TO BE"]
    ShowCodigoC --> ResetForm
    ResetForm --> EndFlow(["🟢 Formulario en Estado Inicial Vacío"])
```

---

## Sección 2: Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Registro exitoso de solicitud estándar sin exceso con modal de cabecera roja y entrega de código (Escenario C - Happy Path)
- **Dado que** la contrata configuró movimientos de materiales dentro del presupuesto cotizado de la orden,
- **Cuando** presiona el botón principal `"Aceptar"` al pie de la grilla de materiales,
- **Entonces** el sistema valida que no existe sobrecosto ni trámites pendientes,
- **Y** despliega el modal emergente `mdlConfirmacionEstandar` con franja superior en rojo sólido (`#ff0000`), exhibiendo:
  - Título destacado: `"¿Está seguro de realizar esta acción?"`
  - Texto descriptivo: `"Al aceptar, se registrará el formulario."`
  - Botón secundario blanco: `"Cerrar"`
  - Botón primario azul marino: `"Aceptar"`
- **Cuando** la contrata presiona el botón `"Aceptar"`,
- **Entonces** el sistema persiste la solicitud en base de datos generando el código correlativo oficial (ej. `"201936029"`),
- **Y** despliega el diálogo emergente de cierre `mdlCodigoSolicitud` mostrando `"Código de Solicitud: 201936029"`,
- **Cuando** el usuario presiona el botón `"Aceptar"` en dicho diálogo,
- **Entonces** la pantalla se limpia y resetea automáticamente retornando a su estado inicial vacío.

### Escenario 2: Registro exitoso de solicitud con exceso presupuestal y evidencia Excel de 40 MB (Escenario B)
- **Dado que** la contrata configuró adiciones de materiales que provocan un incremento económico que supera el monto cotizado inicial,
- **Y** la orden de trabajo no registra solicitudes de exceso previas pendientes,
- **Cuando** presiona el botón `"Aceptar"` al pie de la grilla de materiales,
- **Entonces** se despliega el diálogo modal `mdlExcesoPresupuestal` con el título `"No se puede procesar la solicitud"`,
- **Y** el cuerpo del modal exhibe el desglose financiero exacto:
  - `"No se puede registrar la PO de Material debido a que excede en S/. [Monto Exceso] el monto cotizado de material: S/. [Monto Cotizado]"`
  - `"Monto Cotizado Material: S/. [Monto Cotizado]"`
  - `"Monto Consumido: S/. [Monto Consumido]"`
  - `"Nueva Solicitud: S/. [Nuevo Total]"`
  - `"Exceso: S/. [Monto Exceso]"`
  - `"¿Desea generar una solicitud de ampliación de costo de obra por: S/. [Monto Exceso]?"`
- **Cuando** la contrata adjunta un archivo Excel válido (`.xlsx` o `.xls`) de hasta 40 MB en `fupEvidenciaExcel` bajo la etiqueta `"SUBIR EVIDENCIA EXCESO"`,
- **Y** digita una justificación técnica obligatoria en `txtComentarioExceso`,
- **Y** presiona el botón azul marino `"¡Sí, generar solicitud!"`,
- **Entonces** el archivo se almacena en el bucket Amazon S3 de evidencias de exceso,
- **Y** el sistema registra la Solicitud de Ampliación de Costo en estado pendiente para el Gestor TDP,
- **Y** despliega el modal de confirmación unificado exhibiendo el código correlativo asignado,
- **Y** al cerrar la confirmación, el formulario completo se resetea automáticamente.

### Escenario 3: Bloqueo informativo preventivo por solicitud de exceso pendiente de aprobación (Escenario A)
- **Dado que** la orden de trabajo (PTR) seleccionada registra una Solicitud de Exceso previa en estado pendiente de aprobación,
- **Cuando** la contrata presiona el botón `"Aceptar"` al pie de la grilla de materiales,
- **Entonces** el sistema interrumpe de inmediato la transacción de guardado,
- **Y** despliega la ventana modal `mdlMensajeInformativo` con icono de admiración en círculo naranja (`!`), título `"Mensaje Informativo"` y texto oficial `MSG-FIJ-647`: `"No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."`,
- **Cuando** el usuario presiona el botón `"OK"` (`#3085d6`),
- **Entonces** el modal se cierra retornando a la grilla de materiales intacta, sin alterar la base de datos ni persistir ningún cambio.

### Escenario 4: Validación de obligatoriedad y restricción de tamaño en archivo Excel de exceso
- **Dado que** se encuentra abierto el modal de exceso presupuestal `mdlExcesoPresupuestal`,
- **Cuando** el usuario intenta adjuntar un archivo con extensión no permitida (ej. `.pdf`, `.zip`) o con peso superior a 40 MB,
- **Entonces** el componente `fupEvidenciaExcel` rechaza el archivo emitiendo una alerta visual reactiva,
- **Y** el botón `"¡Sí, generar solicitud!"` permanece deshabilitado hasta que se adjunte un archivo Excel válido ($\le 40$ MB) y se complete el comentario.

### Escenario 5: Cancelación de la solicitud en modal de confirmación estándar
- **Dado que** se encuentra desplegado el modal de confirmación estándar `mdlConfirmacionEstandar`,
- **Cuando** el usuario presiona el botón blanco `"Cerrar"` o la tecla física `ESC`,
- **Entonces** la ventana modal se cierra de inmediato,
- **Y** la grilla de materiales y los campos de cabecera preservan sus valores digitados sin persistir ningún registro en base de datos.

---

## Sección 3: Reglas de Negocio Oficiales y Catálogo de Mensajes

### 3.1 Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad de Identificadores y Montos | Los códigos de ItemPlan, PTR y los montos cotizados originales son inmutables durante toda la evaluación transaccional. |
| `RN-GLO-002` | Segregación SoD / RBAC | La Empresa Colaboradora (`EECC`) genera la solicitud pero no puede auto-aprobarla ni en la bandeja de VR ni en la de excesos. |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La orden de trabajo debe encontrarse en estado `"Aprobado"` con Vale de Reserva válido de 7 dígitos y pertenecer a la contrata autenticada. |
| `RN-FIJ-076` | Bloqueo Transaccional por Solicitud de Exceso Pendiente | Si la PTR cuenta con una Solicitud de Exceso en estado no validado, el sistema interrumpe el registro desplegando el modal informativo `MSG-FIJ-647`. |
| `RN-FIJ-077` | Generación de Solicitud de Exceso con Sustento Excel de 40 MB y Justificación Técnica | Toda solicitud cuyo nuevo monto supere el monto cotizado inicial de materiales exige generar una Solicitud de Ampliación de Costo con archivo Excel obligatorio ($\le 40$ MB en Amazon S3) y justificación técnica en comentario. |

### 3.2 Catálogo Oficial de Mensajes (SSOT Saneada: AS IS vs. TO BE)

| Código Mensaje | Tipo | Texto AS IS (Heredado con Erratas) | Texto Oficial TO BE (Normativo RAE) | Justificación de Saneamiento |
| :---: | :---: | :--- | :--- | :--- |
| **`MSG-FIJ-647`** | Bloqueo | `"No se pueden aplicar los cambios, debido ah que cuenta con una Solicitud de Exceso Pendiente de Aprobacion."` | **`"No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."`** | Corrección de errata gramatical (*"debido ah"* a *"debido a"*), eliminación de coma innecesaria y aplicación de tildes normativas. |
| **`MSG-FIJ-648`** | Advertencia | `"No se pudo procesar la Solicitud / No se puede registrar la po de Material debido ah que excedeen S/.[Monto]... ¿Desea Generar una Solicitud de Ampliacion de Costo de Obra por: S/.[Monto]?"` | **`"No se puede procesar la solicitud: No se puede registrar la PO de Material debido a que excede en S/. [Monto Exceso] el monto cotizado de material: S/. [Monto Cotizado]. ¿Desea generar una solicitud de ampliación de costo de obra por: S/. [Monto Exceso]?"`** | Normalización de acrónimo (*"po"* a *"PO"*), corrección de agramaticalidad (*"ah que excedeen"* a *"a que excede en"*) y tildes oficiales. |
| **`MSG-FIJ-649`** | Confirmación | `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al aceptar, se registrará el formulario"` | **`"¿Está seguro de realizar esta acción? Al aceptar, se registrará el formulario."`** | Uso de mayúsculas y minúsculas normativas y puntuación de cierre de oración. |
| **`MSG-FIJ-650`** | Éxito | Múltiples ventanas redundantes con texto *"Registro realizado, correcto / correcto"* | **`"Operación Exitosa: Se registró la solicitud correctamente. Código de Solicitud: [NRO_SOLICITUD]"`** | Consolidación en un diálogo unificado con entrega del código correlativo y reseteo automático del formulario. |

---

## Sección 4: Especificación Técnica y Contratos OpenAPI

### 4.1 Contratos de API REST (OpenAPI 3.0)
- `POST /api/v1/fija/gestion-vr/solicitudes/evaluar`: Evalúa el tope presupuestal y presencia de excesos previos, determinando si corresponde `ESCENARIO_A_EXCESO_PENDIENTE`, `ESCENARIO_B_EXCESO_PRESUPUESTAL` o `ESCENARIO_C_ESTANDAR`.
- `POST /api/v1/fija/gestion-vr/solicitudes`: Registra la Solicitud de Vale de Reserva estándar en base de datos generando el código correlativo unívoco (Escenario C).
- `POST /api/v1/fija/gestion-vr/solicitudes-exceso`: Endpoint `multipart/form-data` que transfiere la evidencia Excel hacia Amazon S3 ($\le 40$ MB) y persiste la Solicitud de Ampliación de Costo (Escenario B).

### 4.2 Modelo de Datos Relacional (PostgreSQL 16) y Amazon S3
- `fija_gestion_vr.solicitud_vale_reserva`: Cabecera oficial de la solicitud con código correlativo único, estado, centro logístico, almacén y montos.
- `fija_gestion_vr.solicitud_exceso_obra`: Registro de la solicitud de ampliación de costo vinculando el identificador del objeto en S3 (`s3_key_evidencia`), justificación técnica y estado de aprobación.
- `Bucket Amazon S3`: Estructura de almacenamiento bajo el prefijo `excesos-vr/{anio}/{mes}/{codigo_po}_{timestamp}.xlsx` con cifrado SSE-S3/KMS.

### 4.3 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Contrata as Operador EECC (Navegador)
    participant Angular as SPA Angular 18+ (MatDialog)
    participant APIGW as AWS API Gateway (WAF + JWT)
    participant Backend as Microservicio Fija (Spring Boot 3.3)
    participant S3 as Amazon S3 Bucket (Evidencias)
    participant Aurora as Amazon Aurora PostgreSQL

    Note over Contrata, Aurora: 1. Evaluación Presupuestal
    Contrata->>Angular: Clic en botón "Aceptar"
    Angular->>APIGW: POST /api/v1/fija/gestion-vr/solicitudes/evaluar
    APIGW->>Backend: Validar JWT y delegar
    Backend->>Aurora: Consulta excesos pendientes y monto cotizado
    Aurora-->>Backend: Datos financieros

    alt Escenario A: Exceso Pendiente (RN-FIJ-076)
        Backend-->>Angular: 200 OK (ESCENARIO_A_EXCESO_PENDIENTE)
        Angular-->>Contrata: Despliega mdlMensajeInformativo (MSG-FIJ-647)
    else Escenario B: Supera Presupuesto (RN-FIJ-077)
        Backend-->>Angular: 200 OK (ESCENARIO_B_EXCESO_PRESUPUESTAL)
        Angular-->>Contrata: Despliega mdlExcesoPresupuestal
        Contrata->>Angular: Adjunta Excel (<= 40 MB) + comentario + confirma
        Angular->>APIGW: POST /solicitudes-exceso (multipart/form-data)
        Backend->>S3: PutObject (Evidencia Excel)
        Backend->>Aurora: INSERT INTO solicitud_exceso_obra & solicitud_vale_reserva
        Backend-->>Angular: 201 Created (Código Solicitud)
        Angular-->>Contrata: Despliega mdlCodigoSolicitud y resetea pantalla
    else Escenario C: Dentro del Presupuesto (Happy Path)
        Backend-->>Angular: 200 OK (ESCENARIO_C_ESTANDAR)
        Angular-->>Contrata: Despliega mdlConfirmacionEstandar (Franja roja)
        Contrata->>Angular: Clic en "Aceptar"
        Angular->>APIGW: POST /solicitudes
        Backend->>Aurora: INSERT INTO solicitud_vale_reserva
        Backend-->>Angular: 201 Created (Código Solicitud)
        Angular-->>Contrata: Despliega mdlCodigoSolicitud y resetea pantalla
    end
```

---

## Sección 5: Trazabilidad, Dependencias y Evidencias Visuales

### 5.1 Matriz de Trazabilidad y Dependencias
- **Módulo:** HubLean → Gestión VR → Solicitud VR (`/getSolicitudVR`).
- **Flujo Madre:** `FL-FIJ-RT-GETSOLICITUDVR` ([gestion_vr-solicitud_gestion_vr.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md)).
- **Permiso de Sistema:** Permiso de Base de Datos ID `125` (`getSolicitudVR`).
- **Predecesora:** `HU-FIJ-220` (Gestión de Grilla de Materiales de Obra y Kit Material).
- **Sucesora:** `HU-FIJ-290` / `HU-FIJ-215` (Bandeja Solicitud VR y Bandeja de Excesos).

### 5.2 Galería de Evidencias Visuales Locales

#### Escenario A: Solicitud de Exceso Pendiente de Aprobación
![Mensaje Solicitud de Exceso Pendiente](assets/Mensaje%20solicitud%20de%20exceso%20pendiente.png)
*Figura 1: Diálogo modal informativo SweetAlert con icono central naranja (`!`), título `"Mensaje Informativo"` y notificación de bloqueo preventivo.*

#### Escenario B: Modal de Exceso Presupuestal y Ampliación de Costo
![Mensaje de Generación de Exceso](assets/Mensaje%20de%20generación%20de%20exceso.png)
*Figura 2: Modal con desglose de importes comparativos, subida de evidencia Excel (máx. 40 MB), área de comentario técnico y botones de acción.*

#### Confirmación Intermedia de Exceso AS IS
![Confirmación Generación de Exceso](assets/Mensaje%20de%20confirmación%20generación%20de%20exceso.png)
*Figura 3: Diálogo intermedio AS IS `"Se realizó la operación"` con recomendación de validar información.*

#### Escenario C: Confirmación Estándar sin Exceso (Cabecera Roja)
![Mensaje de Validación Estándar](assets/Mensaje%20de%20validación.png)
*Figura 4: Ventana modal con cabecera roja `#ff0000`, título `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?"` y botones `"Cerrar"` / `"Aceptar"`.*

#### Confirmación Estándar Intermedia AS IS
![Mensaje de Confirmación Estándar](assets/Mensaje%20de%20confirmación.png)
*Figura 5: Diálogo intermedio AS IS `"Registro realizado, correcto / correcto"` con check verde.*

#### Entrega de Código Correlativo de Solicitud
![Código de Solicitud](assets/Mensaje%20Codigo%20de%20solicitud.png)
*Figura 6: Diálogo emergente que exhibe la etiqueta `"código:"` seguido del correlativo generado (ej. `"201936029"`).*

#### Cálculo Previo en Grilla de Materiales
![Cálculo Previo de Grilla](assets/Calculo%20previo.png)
*Figura 7: Partidas configuradas con indicador `"total: 719.36"` antes de la evaluación presupuestal.*

### 5.3 Enlaces a Entregables Hermanos en el Repositorio
- [HU-FIJ-221-funcional.md](HU-FIJ-221-funcional.md) — Especificación Funcional Detallada (10 Secciones).
- [HU-FIJ-221-funcional.html](HU-FIJ-221-funcional.html) — Visor Interactivo Funcional (Tailwind + Mermaid Pan & Zoom).
- [HU-FIJ-221-tecnica.md](HU-FIJ-221-tecnica.md) — Especificación Técnica SDD (Spring Boot 3 + Amazon S3 + Aurora).
- [HU-FIJ-221-tecnica.html](HU-FIJ-221-tecnica.html) — Visor Interactivo Técnico en Dark Mode.
