---
id: HU-PO-001
title: "Especificación Funcional: Crear Solicitud de Baja de Sitio con Reubicación"
domain: site
applicable_business_rules:
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-003
  - RN-SIT-004
status: DoR_Ready
last_updated: 2026-09-02
---

# HU-PO-001 -- Especificación Funcional: Crear Solicitud de Baja de Sitio con Reubicación

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `Site` (Sites Inventory / Plan de Obras)  
> **Módulo:** Baja de Sitios  
> **Estado:** Listo para Refinamiento y Planificación de Sprint (DoR Cumplido)  
> **Última Actualización:** 2026-09-02  

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Solución funcional y matriz de controles de pantalla](#22-solución-funcional-y-matriz-de-controles-de-pantalla)
  - [2.3 Delimitación estricta de alcance](#23-delimitación-estricta-de-alcance)
- [3. Matriz de Reglas de Negocio y Validaciones](#3-matriz-de-reglas-de-negocio-y-validaciones)
- [4. Flujo Operativo y Proceso End-to-End](#4-flujo-operativo-y-proceso-end-to-end)
- [5. Prototipos y Estados Visuales (To-Be)](#5-prototipos-y-estados-visuales-to-be)
- [6. Posibles Escenarios Operativos](#6-posibles-escenarios-operativos)
- [7. Criterios de Aceptación (Gherkin BDD para QA)](#7-criterios-de-aceptación-gherkin-bdd-para-qa)
- [8. Evidencias Visuales y Referencias As-Is](#8-evidencias-visuales-y-referencias-as-is)
- [9. Dependencias Funcionales](#9-dependencias-funcionales)
- [10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)](#10-quality-gates-y-criterios-de-listo-dor--dod-funcional)

---

## 1. Declaración de la Historia

**Como** Gestor de Desmontaje / Operador de Infraestructura de Red  
**Quiero** Registrar una solicitud formal de baja de sitio bajo la casuística de reubicación permanente, validando la titularidad TDP, el estado activo del nodo y adjuntando el sustento técnico obligatorio  
**Para** Detener de manera controlada la operación de antenas y enlaces en la estación origen, registrar la inoperatividad transitoria y derivar el expediente a los Comités de Revisión para habilitar la futura alta del nodo en la nueva ubicación geográfica.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
En la operación de infraestructura de telecomunicaciones (*Sites Inventory / Plan de Obras*), existen estaciones base o nodos de red que deben ser retirados de su predio actual para ser trasladados y reubicados en otra zona geográfica.

Para formalizar este proceso sin desincronizar el inventario ni generar cobros indebidos de arrendamiento o penalizaciones:
1. El gestor accede a la opción `SOL. BAJA SITIO` para iniciar el trámite.
2. El sistema valida en tiempo real que el sitio exista, pertenezca a `TDP` (Telefónica / Operador Titular) y se encuentre en estado `ACTIVO`.
3. Al marcar la opción de reubicación, la estación pasa a estado operativo `INOPERATIVO` transitorio y se exige la carga obligatoria del archivo de sustento técnico (PDF, Word o Excel de máx. 10 MB).
4. El gestor confirma la acción en un modal de confirmación y el sistema registra la solicitud con estado `PENDIENTE_COMITE`, generando un correlativo oficial para su seguimiento.

---

### 2.2 Solución funcional y matriz de controles de pantalla

El formulario modal **"CREAR REQUERIMIENTO DE BAJA DE SITIO"** se divide en los siguientes bloques funcionales:

#### Bloque A: Identificación y Estado del Sitio
| Control / Campo en Pantalla | Tipo de Control | Obligatorio | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Código único \*** | Input interactivo con búsqueda | **Sí** | Permite digitar el código único del sitio (ej: `SM00484`). Al completar el código, el sistema consulta el inventario y autocompleta el nombre de estación. Incluye botón `x` para limpiar. |
| **Ayuda contextual** | Microtexto informativo | No | Debajo del código único se valida y muestra: *"Propietario de Servicio debe ser TDP."* |
| **Estado Global \*\*** | Switch / Badge (Verde) | **Sí** | Muestra el estado actual del sitio. Debe ser `ACTIVO` para habilitar el resto del formulario. Si no es activo, el formulario se bloquea preventivamente de inmediato. |
| **Operatividad Global \*\*** | Switch / Badge | **Sí** | Al marcar el switch de reubicación, este indicador pasa automáticamente a `Inoperativo`. |
| **Nombre estación** | Textarea / Solo lectura | No | Campo de solo lectura. Se autocompleta reactivamente tras validar el código único (ej: `REP_SAN_FERNANDO`). |
| **¿Es una reubicación?** | Toggle Switch interactivo | **Sí** | Switch interactivo (`Reubicación`), habilitado por defecto en este flujo operativo. |

#### Bloque B: Sustentos Técnicos y Observaciones
| Control / Campo en Pantalla | Tipo de Control | Obligatorio | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Sustento (Reubicación) \*** | Uploader de Archivo | **Sí** | Componente de carga de archivo. Formatos permitidos: `.pdf, .doc, .docx, .xls, .xlsx`. Límite máximo: **10 MB**. Botón *Elegir archivo*. |
| **Sustento (Opcional)** | Uploader de Archivo | No | Carga voluntaria de documentos complementarios. Formatos: `.pdf, .xls, .xlsx`. Límite: **10 MB**. |
| **Comentario** | Textarea Multilínea | No | Campo de texto libre para observaciones adicionales del gestor (máx. 500 caracteres). |

#### Bloque C: Acción de Confirmación y Guardado
| Control / Campo en Pantalla | Tipo de Control | Obligatorio | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Botón GUARDAR** | Botón Primario (Submit) | **Sí** | Permanece inactivo/deshabilitado hasta cumplir todas las condiciones: código resuelto, estado activo, propietario TDP y archivo de sustento cargado. Al presionar, despliega el modal de confirmación `MSG-CNF-010`. |

---

### 2.3 Delimitación estricta de alcance

> 🚫 **FUERA DE ALCANCE PARA ESTA HU:**  
> En la referencia visual legacy, el flujo funcional de esta historia **termina estrictamente en la acción del botón GUARDAR**.  
> Todo el apartado inferior rotulado como *"PROPIETARIO / SERVICIO / Tipo de Adquisición / Propietario Servicio"* **NO forma parte de este requerimiento** y será abordado en historias posteriores del módulo de contratos.

---

## 3. Matriz de Reglas de Negocio y Validaciones

Las siguientes reglas pertenecen al catálogo oficial del dominio **Site** (`01_glosario/dominios/site.md`):

| Código Regla | Nombre de la Regla | Tipo / Severidad | Comportamiento Funcional | Mensaje Asociado |
| :--- | :--- | :---: | :--- | :--- |
| **`RN-SIT-001`** | **Estados permitidos para Baja** | **Bloqueante Preventivo** | Solo los sitios con Estado Global `ACTIVO` o `SUSPENDIDO` permiten registrar solicitud de baja. Si el sitio está en cualquier otro estado, el formulario se bloquea preventivamente de inmediato al resolver el código. | `MSG-ERR-010` |
| **`RN-SIT-002`** | **Titularidad del Servicio** | **Bloqueante Preventivo** | El propietario del servicio del sitio debe ser estrictamente `TDP`. Si pertenece a un tercero sin convenio se bloquea preventivamente el formulario. | `MSG-ERR-011` / `MSG-ERR-010` |
| **`RN-SIT-003`** | **Sustento Obligatorio de Reubicación** | **Validación Formulario** | Al activar reubicación, es estrictamente obligatorio adjuntar el archivo de sustento técnico (formatos `.pdf, .doc, .docx, .xls, .xlsx`, máx. 10 MB). | `MSG-ERR-012` |
| **`RN-SIT-004`** | **Inoperatividad Automática** | **Transición UI** | Al marcar el switch de reubicación, la *Operatividad Global* cambia automáticamente a `Inoperativo` en la pantalla y en el registro. | N/A |

### Catálogo de Mensajes del Dominio Site
- **`MSG-SUC-010`:** `El sitio {sitio_id} - {nombre_sitio} ha sido dado de baja correctamente.` (Toast de éxito con código correlativo generado).
- **`MSG-CNF-010`:** `¿Está seguro de que desea dar de baja el sitio {nombre_sitio}? Esta acción suspenderá su operación.` (Modal de confirmación previo al guardado).
- **`MSG-ERR-010`:** `El sitio seleccionado no se encuentra en un estado válido para realizar la baja o el propietario no corresponde a TDP.` (Alerta de bloqueo preventivo).
- **`MSG-ERR-011`:** `No es posible dar de baja el sitio {sitio_id} porque mantiene servicios activos de terceros.` (Alerta de bloqueo).
- **`MSG-ERR-012`:** `El motivo y sustento de baja es obligatorio y debe contener un archivo válido (máx. 10MB).` (Validación en el uploader).
- **`MSG-ERR-040`:** `El sitio con código {codigo} no fue encontrado en el inventario activo.` (Alerta de código inexistente).

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    A([Inicio: Gestor accede a 'SOL. BAJA SITIO']) --> B["Digita Código Único ej: SM00484"]
    B --> C{"¿Código existe en inventario?"}
    C -->|No| D["Alerta MSG-ERR-040: Sitio no encontrado"]
    C -->|Sí| E["Autocompleta nombre: REP_SAN_FERNANDO"]
    E --> F{"¿Estado ACTIVO y Propietario TDP?"}
    
    F -->|No: Inactivo o Tercero| G["🚫 BLOQUEO PREVENTIVO INMEDIATO\n- Deshabilita uploader y switches\n- Botón GUARDAR jamás se habilita\n- Muestra alerta MSG-ERR-010"]
    
    F -->|Sí: Válido| H["Activa Switch Reubicación\nOperatividad pasa a 'Inoperativo'"]
    H --> I["Carga archivo de Sustento Técnico obligatorio"]
    I --> J{"¿Archivo válido?\n(Formato permitido y <= 10MB)"}
    J -->|No| K["Alerta en uploader: MSG-ERR-012"]
    J -->|Sí| L["Ingreso opcional de sustento 2 y comentarios"]
    L --> M["Habilita botón 'GUARDAR' y Gestor hace clic"]
    M --> N["Modal de Confirmación MSG-CNF-010"]
    N -->|Cancelar| O([Cierra modal sin persistir datos])
    N -->|Confirmar| P["Procesamiento y Registro de Solicitud"]
    P --> Q{"¿Registro exitoso?"}
    Q -->|No| R["Alerta de error técnico MSG-ERR-001"]
    Q -->|Sí| S["Toast MSG-SUC-010 con Nro Solicitud"]
    S --> T["Expediente derivado a Comités de Revisión"]
    T --> U([Fin: Redirección a Bandeja de Solicitudes])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

- **Estado 1 (Inicial / Modal Vacío):** Campo de código único con foco activo. Switch de reubicación activado. Bloque B (sustentos) y botón *GUARDAR* deshabilitados hasta validar el código.
- **Estado 2 (Sitio Válido Resuelto):** Nombre de estación autocompletado en solo lectura (`REP_SAN_FERNANDO`), badge de estado verde en `Activo`, badge de operatividad gris en `Inoperativo`. Se habilita el componente de carga de archivos.
- **Estado 3 (Bloqueo Preventivo / Poka-Yoke):** Si el código pertenece a un sitio inactivo o no TDP, el sistema presenta un banner rojo con `MSG-ERR-010`. El uploader de archivos y el botón *GUARDAR* quedan permanentemente deshabilitados.
- **Estado 4 (Archivo Adjunto Válido):** Chip verde con el nombre del archivo cargado (`REQUERIMIENTO (2).pdf`), peso en MB y botón de papelera para reemplazar. Botón *GUARDAR* pasa a estado activo (púrpura).
- **Estado 5 (Modal de Confirmación):** Ventana modal emergente con mensaje `MSG-CNF-010` y botones *Cancelar* y *Confirmar*.
- **Estado 6 (Toast de Éxito):** Notificación flotante verde con mensaje `MSG-SUC-010` y correlativo generado (`REQ-BAJA-2026-00484`).

---

## 6. Posibles Escenarios Operativos

### Escenario 01 -- Creación Exitosa de Solicitud de Baja con Reubicación (Happy Path)
El gestor ingresa `SM00484`, el sistema resuelve `REP_SAN_FERNANDO`, valida que el estado global es `Activo` y propietario `TDP`. Se activa la reubicación, la operatividad cambia a `Inoperativo`. Se adjunta el archivo PDF `REQUERIMIENTO (2).pdf` (4.5 MB), se digita el comentario y se presiona *GUARDAR*. Se confirma el modal `MSG-CNF-010`; el sistema crea la solicitud con estado `PENDIENTE_COMITE` y muestra el mensaje `MSG-SUC-010`.

### Escenario 02 -- Cancelación voluntaria en Modal de Confirmación
El gestor completa los datos y presiona *GUARDAR*. Al desplegarse el modal `MSG-CNF-010`, hace clic en *Cancelar*. El modal se cierra sin persistir cambios y los datos en pantalla se conservan intactos para permitir correcciones.

### Escenario 03 -- Bloqueo Preventivo Inmediato por Estado Inactivo o Propietario No TDP (Poka-Yoke)
El gestor ingresa un código correspondiente a un nodo inactivo o de un operador externo. El sistema aplica bloqueo preventivo inmediato: valida el estado al resolver el código, deshabilita de raíz el switch de reubicación, bloquea la carga de sustentos y mantiene el botón *GUARDAR* permanentemente inhabilitado, mostrando la alerta `MSG-ERR-010`. El usuario nunca llega a presionar *GUARDAR* sobre un sitio inválido.

### Escenario 04 -- Carga de Archivo Inválido o Superior a 10 MB
El gestor intenta subir un archivo `.zip` o un documento de 15 MB. El componente de carga rechaza el archivo de inmediato, emite `MSG-ERR-012` y mantiene el botón *GUARDAR* deshabilitado.

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

### Criterio 01 -- Creación exitosa de requerimiento de baja con reubicación (Happy Path)
```gherkin
Dado que el Gestor de Desmontaje ha iniciado sesión en Sites Inventory
Y se encuentra en la pantalla "CREAR REQUERIMIENTO DE BAJA DE SITIO"
Y el sitio con código "SM00484" está en estado "ACTIVO" con propietario "TDP"
Cuando el gestor digita el código "SM00484"
Y el sistema autocompleta el nombre de estación "REP_SAN_FERNANDO"
Y activa el toggle switch de "Reubicación"
Y adjunta el archivo obligatorio "REQUERIMIENTO (2).pdf" de 4.5 MB
Y hace clic sobre el botón "GUARDAR"
Y confirma la acción en el modal con mensaje "MSG-CNF-010"
Entonces el sistema crea la solicitud con estado "PENDIENTE_COMITE"
Y asigna el código correlativo de solicitud "REQ-BAJA-2026-00484"
Y retorna el mensaje de éxito "MSG-SUC-010: El sitio SM00484 - REP_SAN_FERNANDO ha sido dado de baja correctamente."
```

### Criterio 02 -- Bloqueo Preventivo Inmediato por Estado Inactivo o Propietario No TDP (RN-SIT-001 / RN-SIT-002)
```gherkin
Dado que el sitio "SM99999" pertenece a un operador externo o está en estado "INACTIVO"
Cuando el gestor ingresa el código "SM99999" en el formulario
Entonces el sistema valida inmediatamente el estado y titularidad en tiempo real
Y bloquea de inmediato los controles del formulario (deshabilita uploader y switch de reubicación)
Y mantiene el botón "GUARDAR" permanentemente deshabilitado
Y presenta la alerta informativa "MSG-ERR-010: El sitio seleccionado no se encuentra en un estado válido para realizar la baja o el propietario no corresponde a TDP."
```

### Criterio 03 -- Validación de Sustento Mandatorio de Reubicación (RN-SIT-003)
```gherkin
Dado que el gestor ingresó un sitio válido y activó el switch "Reubicación"
Cuando intenta hacer clic en "GUARDAR" sin haber adjuntado el archivo en "Sustento (Reubicacion) *"
Entonces el sistema no despliega el modal de confirmación
Y resalta el campo de archivo mostrando el mensaje "MSG-ERR-012: El motivo y sustento de baja es obligatorio y debe contener un archivo válido (máx. 10MB)."
```

### Criterio 04 -- Cancelación en Modal de Confirmación
```gherkin
Dado que el formulario contiene datos válidos y el sustento adjunto
Cuando el gestor presiona "GUARDAR" y se presenta el modal "MSG-CNF-010"
Y el gestor hace clic en "Cancelar"
Entonces el modal se cierra
Y no se persiste ningún cambio en el sistema
Y los datos digitados se mantienen en pantalla.
```

---

## 8. Evidencias Visuales y Referencias As-Is

![Captura Solicitud de Baja de Sitio](assets/solicitud_de_baja_sitio.png)

> **Inspección de la Pantalla Origen (As-Is):**
> - Modal de creación en plataforma legacy *Sites Inventory*.
> - Campos dentro de alcance: `Código único *` (`SM00484`), texto informativo de validación (*"Propietario de Servicio debe ser TDP"*), `Estado Global` (`Activo`), `Operatividad Global` (`Inoperativo`), `Nombre estacion` (`REP_SAN_FERNANDO`), switch de `Reubicación` activado, uploader obligatorio `REQUERIMIENTO (2).pdf`, sustento opcional, comentarios y botón `GUARDAR`.
> - **Sección excluida:** La grilla inferior de servicios y propietarios queda fuera del alcance de esta historia.

---

## 9. Dependencias Funcionales

- **Precedentes:** `US-000` — Módulo de Búsqueda y Detalle de Sitios (para autocompletado y validación de estado).
- **Posteriores:** `US-PO-002` — Evaluación y Dictamen por Comités de Revisión; `US-PO-003` — Búsqueda y Saneamiento (Emisión del Requerimiento de Alta).
- **Bloqueantes:** Ninguno.

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

### Definition of Ready (DoR Funcional - Cumplido)
- [x] Reglas de negocio confirmadas en el dominio Site (`RN-SIT-001`, `RN-SIT-002`, `RN-SIT-003`, `RN-SIT-004`).
- [x] Matriz de campos y comportamientos de pantalla definidos y delimitados hasta el botón GUARDAR.
- [x] Bloqueo preventivo Poka-Yoke explicitado para evitar intentos inválidos de guardado.
- [x] 4 Criterios de Aceptación Gherkin BDD especificados para QA.
- [x] Evidencia visual As-Is analizada y mapeada.

### Definition of Done (DoD Funcional - Para Cierre de Sprint)
- [ ] Pantalla implementada en Angular 17+ validada por el Product Owner.
- [ ] Pruebas funcionales de QA ejecutadas con 100% de escenarios Gherkin superados.
- [ ] Manual operativo / guía de usuario actualizada.
