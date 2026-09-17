---
id: HU-FIJ-018
title: "Especificación Funcional: Motor de Tipificación Operativa O&M y Reglas de Cotización"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-006
  - RN-FIJ-041
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-018 — Especificación Funcional: Motor de Tipificación Operativa O&M y Reglas de Cotización

## 1. Identificación y Actores

- **Código:** HU-FIJ-018
- **Módulo:** Plan de Obras -> Operaciones y Mantenimiento -> Motor de Tipificación y Cotizaciones
- **Actores:**
  - **Gestor Integratel / Registrador de Averías:** Usuario que documenta el siniestro, corte o mantenimiento periódico.
  - **Contratista / Empresa Colaboradora:** Entidad que remite la proforma y presupuesto de cotización técnica para obras especiales.

---

## 2. Descripción de la Funcionalidad

El motor de tipificación O&M evalúa la naturaleza del proyecto seleccionado y determina de manera automática las exigencias documentales y financieras para la apertura del Itemplan:
- **Proyectos Especiales por Siniestro o Emergencia:** En eventos no programados (rotura de cable por excavación de terceros, robo de conductores, caídas de postes vehiculares), la contrata debe someter una cotización formal. El sistema obliga a adjuntar el archivo PDF de presupuesto detallado y verifica que el costo unitario supere cero.
- **Rutas de Mantenimiento:** Para recorridos de mantenimiento preventivo, se suprime la exigencia de cotizaciones individuales por evento; el usuario únicamente especifica la cantidad de rutas a inspeccionar y el sistema aplica las tarifas contractuales fijadas en el baremo.
- **Mantenimientos Ordinarios OPEX:** Obras menores recurrentes que se imputan de forma directa al centro de costo operativo sin requerir sustentos previos.

---

## 3. Matriz de Controles de Interfaz de Usuario

| Control / Campo | Tipo | Obligatoriedad | Estado Inicial | Comportamiento Funcional |
| :--- | :--- | :---: | :---: | :--- |
| **Insignia de Tipología** | Etiqueta / Badge informativo | N/A | Visible | Refleja la clasificación resuelta: *Especial (Siniestro)*, *Ruta de Mantenimiento* u *Ordinario OPEX*. |
| **Uploader de Cotización PDF** | Selector de archivo (File Upload) | **Condicional** (Obligatorio en Especiales) | Oculto o inactivo en Rutas/Ordinarios | Permite adjuntar archivos en formato `.pdf` de hasta 25 MB. Su carga es bloqueante en Proyectos Especiales. |
| **Cantidad de Rutas** | Campo numérico entero | **Condicional** (Obligatorio en Rutas) | Oculto en Especiales/Ordinarios | Campo editable para ingresar el número de rutas a intervenir (debe ser mayor a 0). |
| **Cálculo de Mano de Obra y Materiales** | Panel resumen de costos | N/A | Solo lectura | Muestra el total liquidado de acuerdo con la tipología seleccionada y los parámetros ingresados. |

---

## 4. Diagrama de Flujo Funcional

```mermaid
flowchart TD
    Start(["🟢 Proyecto O&M y Contratista seleccionados"]) --> EvalType{"¿Cuál es la tipología del Proyecto? (RN-FIJ-041)"}
    
    EvalType -- "Proyectos Especiales (Siniestros / Cortes)" --> SpecialFlow["Exige cotización previa y tarifa unitaria > 0"]
    SpecialFlow --> CheckPDF{"¿Se adjuntó archivo PDF de cotización?"}
    CheckPDF -- "No" --> BlockSave["Bloquea guardado y muestra MSG-FIJ-041"]
    BlockSave --> EndError(["🔴 Requiere adjuntar documento de cotización"])
    CheckPDF -- "Sí" --> ValidatePDF["Verifica integridad de archivo PDF"]
    ValidatePDF --> ProceedSpecial["Registra cotización en la contrata y prepara Itemplan"]
    
    EvalType -- "Rutas de Mantenimiento" --> RouteFlow["Exime de cotización manual y solicita 'Cantidad de Rutas'"]
    RouteFlow --> InputRoutes["Gestor ingresa Cantidad de Rutas (> 0)"]
    InputRoutes --> AutoCalc["Calcula automáticamente importe de MO y materiales"]
    AutoCalc --> ProceedRoute["Prepara Itemplan con costos liquidados"]
    
    EvalType -- "Ordinarios OPEX" --> OrdinaryFlow["Exime de cotización e imputa costo unitario base"]
    OrdinaryFlow --> ProceedOrdinary["Prepara Itemplan con gasto corriente"]
    
    ProceedSpecial --> EndSuccess(["🔴 Listo para transición de estado"])
    ProceedRoute --> EndSuccess
    ProceedOrdinary --> EndSuccess
```

---

## 5. Reglas de Negocio Aplicables

- **`RN-GLO-002` - Control RBAC y Autenticación:** Verifica que el usuario cuente con los permisos funcionales requeridos.
- **`RN-GLO-006` - Almacenamiento Seguro de Evidencias Digitales:** Los expedientes de cotización deben almacenarse en repositorios seguros con versionado, control de acceso y enlaces temporales.
- **`RN-FIJ-041` - Motor de Tipificación Operativa O&M y Reglas de Cotización:** Establece los requisitos documentales y tarifarios según la tipología del proyecto (Especiales con cotización PDF obligatoria, Rutas con cálculo automatizado y Ordinarios con imputación directa).

---

## 6. Mensajes del Sistema

- **`MSG-FIJ-041`:** "Cotización requerida: Los Proyectos Especiales de O&M (Daños/Cortes/Robos) exigen adjuntar el archivo de cotización PDF."
- **`MSG-FIJ-041A`:** "Error de tarifa: El subproyecto de mantenimiento no cuenta con costo unitario de mano de obra válido."

---

## 7. Escenarios de Aceptación (BDD)

```gherkin
@HU-FIJ-018
Característica: Motor de Tipificación Operativa O&M y Reglas de Cotización

  Escenario: Carga obligatoria de archivo de cotización en Proyectos Especiales
    Dado que el usuario registra una obra de atención de corte clasificada como "Proyecto Especial"
    Cuando intenta registrar el Itemplan sin haber adjuntado el archivo PDF de cotización
    Entonces el sistema bloquea el registro mostrando el mensaje MSG-FIJ-041
    Y la obra no es creada hasta adjuntar el archivo

  Escenario: Registro automático sin cotización para Rutas de Mantenimiento
    Dado que el usuario registra un mantenimiento preventivo de rutas
    Cuando introduce "4" en el campo Cantidad de Rutas y confirma la creación
    Entonces el sistema no solicita el archivo PDF de cotización
    Y genera los costos de mano de obra y materiales aplicando el baremo de rutas
```
