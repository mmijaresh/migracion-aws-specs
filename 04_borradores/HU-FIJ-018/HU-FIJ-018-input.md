---
id: HU-FIJ-018
title: "Registro Individual de Itemplan O&M: Motor de Tipificación Operativa O&M y Reglas de Cotización"
epic: Dominio Fija / Operaciones y Mantenimiento (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: operaciones_mantenimiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-016
  - HU-FIJ-017
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-006
  - RN-FIJ-041
status: Draft
priority: High
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-019
  - HU-FIJ-020
---

# [INPUT BRIEF AVANZADO] HU-FIJ-018: Motor de Tipificación Operativa O&M y Reglas de Cotización

> **Estado del Documento:** Borrador Funcional - Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-14  
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestión O&M -> Registro de Itemplan OIM  
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_itemplan_oim.md`  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde análisis funcional del motor de tipificación O&M.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Contrato REST target Spring Boot 3 pendiente de definición técnica.  

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-018` ✅ **[Dato Entregado]**
- **Título:** Motor de Tipificación Operativa O&M y Reglas de Cotización ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean (Módulo de Tipificación O&M) ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> División -> Plan de Obras -> Operaciones y Mantenimiento -> Registro Obra OIM -> Tipificación O&M ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Registrador Averías / Gestor Mantenimiento ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Clasificar automáticamente la obra registrada según la tipología del proyecto O&M en tres categorías (Proyectos Especiales por Siniestro/Daño, Rutas de Mantenimiento u Ordinarios OPEX) e imponer las reglas de cotización y carga de expedientes PDF correspondientes ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Asegurar el adjunto obligatorio de sustentos económicos en siniestros y automatizar el cálculo tarifario en rutas sin exigir cotización manual donde no se requiere ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual (✅ Entregado):** O&M maneja diferentes naturalezas de intervención. Los siniestros y contingencias (robos de cables, cortes de fibra, daños por terceros, emergencias y monetización) requieren cotización formal enviada por la EECC. Las rutas de mantenimiento preventivo operan por volumen de kilómetros/rutas. Los mantenimientos ordinarios aplican gasto corriente directo.
- **Paso previo en la operación (✅ Entregado):** Asignación del Territorio y la EECC mantenedora (`HU-FIJ-017`).
- **Paso posterior en la operación (✅ Entregado):** Evaluada la cotización, la obra pasa a la máquina de estados O&M para determinar si transiciona de inmediato a `EN OBRA` o ingresa al circuito de aprobación (`HU-FIJ-019`).
- **Premisa de Estado Operativo (✅ Entregado):** Para Proyectos Especiales, la falta de archivo PDF de cotización o un costo unitario de mano de obra menor o igual a cero bloquea transaccionalmente el guardado.

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Matriz de Tipificación Operativa O&M (`RN-FIJ-041`)

| Tipología O&M | Condición / Proyectos Legacy | Exigencia Cotización | Carga Adjunto PDF | Parámetros Adicionales | Estado Auditoría |
| :--- | :--- | :---: | :---: | :--- | :---: |
| **Proyectos Especiales** <br>(Daños, Cortes, Robos, Emergencias, Monetización) | Proyectos de contingencia por siniestro o adecuación. | **Requerida** | **Obligatorio (PDF)** | Requiere tarifa de mano de obra configurada mayor a cero. Actualiza la cotización inicial en la contrata. | ✅ **[Dato Entregado]** |
| **Rutas de Mantenimiento** <br>(Capex / Opex) | Proyectos de mantenimiento preventivo/correctivo por trazado. | **Exenta** | Opcional | Exige `Cantidad de Rutas > 0`. Dispara cálculo automático de MO (partida 23109-6) y materiales de rutas. | ✅ **[Dato Entregado]** |
| **Proyectos Ordinarios OPEX** | Mantenimientos menores y gastos operativos corrientes. | **Exenta** | Opcional | Utiliza el costo unitario de mano de obra base configurado en el subproyecto. | ✅ **[Dato Entregado]** |

### 3.2 Componente Uploader de Cotización en Proyectos Especiales

| Control / Evento | Comportamiento Funcional | Estado Auditoría |
| :--- | :--- | :---: |
| **Uploader Adjunto PDF** | En Proyectos Especiales, renderiza de forma obligatoria el componente de carga de archivo (`fileupload`). Valida formato `.pdf` y límite de tamaño. | ✅ **[Dato Entregado]** |
| **Validación de Carga** | Si el gestor intenta guardar un Proyecto Especial sin adjuntar el archivo de cotización, el sistema detiene el envio y muestra la alerta de error. | ✅ **[Dato Entregado]** |
| **Almacenamiento del Adjunto** | Al procesar la transacción, guarda el archivo en la ruta de expedientes de cotización (`uploads/cotizacion/{itemplan}/`) asociándolo al Itemplan emitido. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio Específicas (`01_glosario/reglas_negocio/fija.md`)

- **`RN-FIJ-041` - Motor de Tipificación Operativa O&M y Reglas de Cotización:** Todo Itemplan registrado en el módulo O&M se clasifica en una de tres tipologías operativas:
  - *Proyectos Especiales (Daños, Cortes, Robos, Emergencias, Monetización):* Exigen cotización previa obligatoria, carga obligatoria de archivo de cotización PDF y validación de tarifa de mano de obra previa activa.
  - *Rutas de Mantenimiento:* Eximen de cotización manual previa, requieren ingresar una `Cantidad de Rutas` mayor a cero y calculan automáticamente el costo de mano de obra y materiales.
  - *Proyectos Ordinarios OPEX:* Eximen de cotización manual previa e imputan directamente el gasto operativo según el costo unitario del subproyecto.

---

## 5. Mensajes de Sistema (`01_glosario/dominios/fija.md`)

- **`MSG-FIJ-041`:** "Cotización requerida: Los Proyectos Especiales de O&M (Daños/Cortes/Robos) exigen adjuntar el archivo de cotización PDF."
- **`MSG-FIJ-041A`:** "Error de tarifa: El subproyecto de mantenimiento no cuenta con costo unitario de mano de obra válido."

---

## 6. Integraciones y Servicios (Target REST / OpenAPI)

| Servicio Target | Método REST | Descripción Funcional | Estado |
| :--- | :---: | :--- | :--- |
| `/api/v1/fija/oim/itemplans/{itemplan}/cotizacion` | `POST` | Endpoint multipart para el envío del archivo PDF de cotización de Proyectos Especiales O&M. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
Característica: Motor de Tipificación Operativa O&M y Reglas de Cotización

  Escenario: Carga obligatoria de archivo PDF en Proyecto Especial por Corte de Fibra
    Dado que el gestor selecciona un Proyecto Especial clasificado como "Cortes/Robos de Fibra"
    Cuando intenta confirmar el registro del Itemplan sin adjuntar el archivo PDF de cotización
    Entonces el sistema bloquea el guardado
    Y notifica el error MSG-FIJ-041 exigiendo el documento de sustento

  Escenario: Exención de cotización y cálculo de Rutas de Mantenimiento
    Dado que el gestor selecciona un proyecto de "Rutas Ordinarias OPEX"
    Cuando ingresa el valor "3" en el campo Cantidad de Rutas
    Entonces el sistema marca la obra como exenta de cotización previa
    Y calcula automáticamente los montos de mano de obra y materiales de rutas sin exigir archivo PDF
```
