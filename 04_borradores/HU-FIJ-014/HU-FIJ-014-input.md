---
id: HU-FIJ-014
title: "Interfaz de Captura de Registro Itemplan Fija: Formalizacion de Obra, Sustentos (40 MB), Codigo Itemplan y Bifurcacion de Estados Iniciales"
epic: Dominio Fija / Gestion de Obras (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-CONSULTA-OBRAS"
bounded_context: gestion_obras
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-011
  - HU-FIJ-012
  - HU-FIJ-013
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-038
status: Draft
priority: Critical
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-011
  - HU-FIJ-012
  - HU-FIJ-013
---

# [INPUT BRIEF AVANZADO] HU-FIJ-014: Formalizacion de Obra, Sustentos (40 MB), Codigo Itemplan y Bifurcacion de Estados Iniciales

> **Estado del Documento:** Borrador Funcional - Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-14  
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestion Integratel -> Registro de Itemplan  
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_individual_itemplan.md`  
> **Leyenda de Auditoria:**  
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde analisis del sistema legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Contrato REST/OpenAPI target pendiente de definicion tecnica.  

---

## 1. Identificacion del Requerimiento

- **Codigo / ID de Historia:** `HU-FIJ-014` ✅ **[Dato Entregado]**
- **Titulo:** Formalizacion de Obra, Sustentos (40 MB), Codigo Itemplan y Bifurcacion de Estados Iniciales ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean ✅ **[Dato Entregado]**
- **Modulo Funcional:** HubLean -> Gestion Integratel -> Registro Obra -> Formalización y Confirmación Final ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Gestor de Obra / Gestor OO.PP ✅ **[Dato Entregado]**
- **Accion / Necesidad (Quiero):** Seleccionar los atributos de formalizacion (Empresa Electrica, Requiere Cotizacion), adjuntar el documento de sustento con limite maximo de 40 MB, procesar el registro para la emision del codigo unico `YY-XXXXXXXXXX` y derivar automaticamente la obra a su estado inicial de acuerdo al tipo de subproyecto ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Completar el expediente de alta de obra con sustento documental formal, generar una identificacion unica e inalterable del Itemplan y asegurar el ruteo correcto del flujo de vida operativo sin cuellos de botella manuales ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual (✅ Entregado):** Con los datos presupuestales (`HU-FIJ-011`), georreferenciales (`HU-FIJ-012`) y territoriales/contrata (`HU-FIJ-013`) completados, el gestor finaliza la captura mediante la formalizacion administrativa y la carga del archivo de sustento técnico/económico.
- **Paso previo en la operacion (✅ Entregado):** Verificacion y confirmacion de la Zonal, EECC y Nombre del Plan (`HU-FIJ-013`).
- **Paso posterior en la operacion (✅ Entregado):** El sistema asigna el codigo unico `YY-XXXXXXXXXX` (ej. `26-3510900001`) y bifurca el registro hacia su respectivo estado inicial de flujo (`PRE-REGISTRO`, `PRE-DISEÑO`, `PDT. OC`, `EN APROBACIÓN` / `EN OBRA` o Vinculación a Itemplan Madre OO.PP).
- **Premisa de Estado Operativo (✅ Entregado):** La validacion de tamano del sustento (40 MB maximo) opera tanto a nivel de cliente (browser validator) como a nivel de servidor (interceptor multi-part). La bifurcacion de estados es completamente automatica y basada en las reglas parametrizadas del subproyecto.

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Atributos de Formalizacion Administrativa

| Control / Campo | Tipo | Obligatorio | Comportamiento Funcional | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Empresa Electrica** | Selector desplegable (Dropdown) | **Si** | Carga el catalogo nacional de distribuidoras electricas (ej. `ENEL`, `LUZ DEL SUR`, `HIDRANDINA`, `SEAL`, `ELECTROPERU`, `OTRA`). Permite asociar la entidad reguladora de permisos de infraestructura en via publica. | ✅ **[Dato Entregado]** |
| **Requiere Cotizacion** | Selector binario (`SI` / `NO`) | **Si** | Determina el circuito tarifario: `SI` indica que la obra requiere cotizacion formal de Mano de Obra (MO) y Materiales (MAT) por la EECC; `NO` indica costeo por baremo estandar predefinido. Para proyectos de Transporte, Varios y Emergencias viene forzado en `SI` y deshabilitado. | ✅ **[Dato Entregado]** |
| **Archivo de Sustento** | Componente Uploader drag & drop | **Si** | Permite adjuntar el expediente de sustento técnico/económico (.pdf, .xlsx, .doc, .zip). Aplica restriccion estricta de tamano maximo de **40 MB**. Si el archivo supera 40 MB, la interfaz bloquea el envio y notifica error inmediato. | ✅ **[Dato Entregado]** |

### 3.2 Generacion Algoritmica del Codigo Itemplan

| Elemento / Regla | Comportamiento Funcional | Estado |
| :--- | :--- | :--- |
| **Estructura del Codigo** | El sistema genera una cadena alfanumerica inalterable con el formato `YY-XXXXXXXXXX`, donde `YY` corresponde a los ultimos 2 digitos del anio en curso (ej. `26` para 2026) y `XXXXXXXXXX` es un correlativo numerico de 10 digitos. | ✅ **[Dato Entregado]** |
| **Unicidad e Inmutabilidad** | El codigo asignado es unico en todo el sistema. Una vez emitido, queda asociado al registro y no puede ser modificado ni reutilizado. | ✅ **[Dato Entregado]** |

### 3.3 Motor de Bifurcacion de Estados Iniciales (`RN-FIJ-038`)

| Tipo de Subproyecto / Condicion | Estado Inicial Asignado | Descripcion del Circuito Operativo | Estado |
| :--- | :--- | :--- | :--- |
| **Planta Externa (PEXT) / Mayorista / Edificios** | `PRE-REGISTRO` | Circuito estandar. Requiere aprobacion inicial de expediente y diseño antes de pasar a tramite de licencias o solicitud de Orden de Compra. | ✅ **[Dato Entregado]** |
| **Planta Interna (PIN)** | `PRE-DISEÑO` | Circuito optimizado para trabajos en nodos y centrales. Al no requerir licencias municipales de via publica, ingresa directamente a la fase de elaboracion de diseño. | ✅ **[Dato Entregado]** |
| **Rutas (Proyectos con Ruta)** | `PDT. OC` | El sistema realiza la autoliquidacion inmediata de la partida de Mano de Obra `23109-6` y el kit preconfigurado de 12 materiales basicos, derivando la obra directamente a estado Pendiente de Orden de Compra (`PDT. OC`). | ✅ **[Dato Entregado]** |
| **Emergencias** | `EN APROBACIÓN` / `EN OBRA` | Circuito express por siniestro o averia critica. Salta la espera de Orden de Compra formal y genera un Vale de Reserva de materiales inmediato para permitir la atencion prioritaria en campo. | ✅ **[Dato Entregado]** |
| **Obra Publica (OO.PP)** | `PRE-REGISTRO` / `DISEÑO EJECUTADO` | Se vincula obligatoriamente al Itemplan Madre (que financia los estudios y diseños previos mediante las partidas `11000-0`, `11001-9` y `11002-7`). El hijo derivado se orienta exclusivamente a la ejecucion de MO y MAT. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio Especificas (`01_glosario/reglas_negocio/fija.md`)

- **`RN-FIJ-038` - Motor de Bifurcacion de Estado Inicial por Tipo de Obra:** Todo Itemplan Fija registrado se asigna a su estado inicial de forma automatica en funcion de la tipologia del subproyecto: PEXT/Mayorista -> `PRE-REGISTRO`; PIN -> `PRE-DISEÑO`; Rutas -> `PDT. OC` (con MO `23109-6` y 12 materiales); Emergencias -> `EN APROBACIÓN` / `EN OBRA` (Vale de Reserva); Obra Pública -> Vinculacion a Itemplan Madre (partidas `11000-0`, `11001-9`, `11002-7`).
- **Restriccion de Sustento (40 MB):** Todo expediente de registro individual de obra debe adjuntar un unico archivo comprimido o documento digitalizado cuyo peso no exceda los 40 Megabytes.

---

## 5. Mensajes de Sistema (`01_glosario/dominios/fija.md`)

- **`MSG-FIJ-038`:** "Registro exitoso de Itemplan {itemplan}: Obra formalizada correctamente en estado inicial {estado_inicial}."
- **`MSG-FIJ-038C`:** "Error de formalizacion: El archivo de sustento adjunto ({nombre_archivo}) excede el limite maximo permitido de 40 MB."

---

## 6. Integraciones y Servicios (Target REST / OpenAPI)

| Servicio Target | Metodo REST | Descripcion Funcional | Estado |
| :--- | :---: | :--- | :--- |
| `/api/v1/fija/itemplans` | `POST` | Registrar de forma transaccional el nuevo Itemplan Fija, procesar upload (40 MB) y retornar codigo asignado y estado inicial. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |
| `/api/v1/fija/itemplans/{itemplan}/sustento` | `POST` | Endpoint dedicado para la carga multipart de archivos de sustento hasta 40 MB. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @registro_itemplan_fija
Característica: Formalización de Obra, Sustentos (40 MB) y Bifurcación de Estados Iniciales

  @smoke @happy_path
  Escenario: Carga exitosa de archivo de sustento dentro del límite de 40 MB
    Dado que el gestor está en el paso final de formalización del formulario
    Cuando adjunta el archivo "sustento_tecnico_obra.zip" de 25 MB
    Entonces el sistema valida el peso del archivo dentro del límite de 40 MB
    Y habilita el botón de confirmación final de registro

  @validation @negative
  Escenario: Rechazo preventivo de archivo de sustento superior a 40 MB
    Dado que el gestor adjunta un archivo de sustento "planos_completos.zip" de 45 MB
    Cuando el componente de carga procesa el archivo
    Entonces el sistema bloquea la carga inmediata en pantalla
    Y notifica la alerta MSG-FIJ-038C indicando el exceso del límite de 40 MB

  @happy_path
  Escenario: Registro y bifurcación automática a PRE-DISEÑO para subproyecto PIN
    Dado que el gestor formaliza un registro para un subproyecto de Planta Interna (PIN)
    Cuando presiona el botón "Guardar e Iniciar Obra"
    Entonces el sistema genera el código único YY-XXXXXXXXXX (ej. "26-3510900001")
    Y asigna automáticamente el estado inicial "PRE-DISEÑO" al Itemplan creado
    Y muestra el mensaje de éxito MSG-FIJ-038
```
