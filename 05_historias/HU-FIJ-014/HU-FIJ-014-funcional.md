---
id: HU-FIJ-014
title: "Especificación Funcional: Formalización de Obra, Sustentos (40 MB), Código Itemplan y Bifurcación"
domain: fija
bounded_context: gestion_obras
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-038
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-014 — Especificación Funcional: Formalización de Obra, Sustentos y Bifurcación

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Gestión Integratel → Registro Obra → Formalización y Confirmación Final

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Gestor de Obra / Gestor OO.PP  
**Quiero** Seleccionar los atributos de formalización (Empresa Eléctrica, Requiere Cotización), adjuntar el documento de sustento con límite máximo de 40 MB, procesar el registro para la emisión del código único `YY-XXXXXXXXXX` y derivar automáticamente la obra a su estado inicial de acuerdo al tipo de subproyecto  
**Para** Completar el expediente de alta de obra con sustento documental formal, generar una identificación única e inalterable del Itemplan y asegurar el ruteo correcto del flujo de vida operativo sin cuellos de botella manuales.

---

## 2. Descripción del Requerimiento

### 2.1 Controles de Formalización Administrativa
- **Empresa Eléctrica:** Concesionaria responsable de postes y canalizaciones (`ENEL`, `LUZ DEL SUR`, etc.).
- **Requiere Cotización:** `SI` (cotización obligatoria de MO y MAT) o `NO` (baremo estándar).
- **Archivo de Sustento:** Carga de archivo técnico (.pdf, .xlsx, .doc, .zip) con límite de **40 MB**.

### 2.2 Código Único de Itemplan Fija
- Estructura inmutable: `YY-XXXXXXXXXX`, donde `YY` representa los últimos 2 dígitos del año (ej. `26`) y `XXXXXXXXXX` es un correlativo numérico de 10 dígitos.

### 2.3 Motor de Bifurcación de Estados Iniciales (`RN-FIJ-038`)

```mermaid
flowchart TD
    Submit(["🟢 Gestor confirma Registro e Inicia Obra"]) --> CheckSubtype{"¿Qué tipología es el Subproyecto?"}
    CheckSubtype -- "PEXT / Mayorista" --> StatePreReg["Estado Inicial: PRE-REGISTRO"]
    CheckSubtype -- "Planta Interna (PIN)" --> StatePreDis["Estado Inicial: PRE-DISEÑO"]
    CheckSubtype -- "Rutas (con Ruta)" --> StatePdtOc["Estado Inicial: PDT. OC (Autoliquida MO 23109-6)"]
    CheckSubtype -- "Emergencias" --> StateEnObra["Estado Inicial: EN OBRA (Vale de Reserva inmediato)"]
    CheckSubtype -- "Obra Pública (OO.PP)" --> StateMadre["Vinculación obligatoria a Itemplan Madre"]
    StatePreReg --> End(["🔴 Itemplan Formalizado (MSG-FIJ-038)"])
    StatePreDis --> End
    StatePdtOc --> End
    StateEnObra --> End
    StateMadre --> End
```

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Perfiles GESTOR, GESTOR DE OBRA, GESTOR OO.PP |
| `RN-FIJ-038` | Motor de Bifurcación de Estados | Ruteo automático hacia PRE-REGISTRO, PRE-DISEÑO, PDT. OC o EN OBRA |
| Restricción Sustento | Límite 40 MB | Bloquea cargas de archivos que excedan los 40 MB |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-038` | Éxito | "Registro exitoso de Itemplan {itemplan}: Obra formalizada correctamente en estado inicial {estado_inicial}." |
| `MSG-FIJ-038C` | Error | "Error de formalizacion: El archivo de sustento adjunto ({nombre_archivo}) excede el limite maximo permitido de 40 MB." |

---

## 5. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-014 @smoke @happy_path
Escenario: Registro exitoso y bifurcación a PDT. OC para proyecto Rutas
  Dado que el gestor formaliza una obra para el subproyecto con rutas "RUTAS METROPOLITANAS"
  Y adjunta el archivo "sustento_ruta.pdf" de 12 MB
  Cuando presiona "Guardar e Iniciar Obra"
  Entonces el sistema emite el código "26-XXXXXXXXXX"
  Y asigna el estado inicial "PDT. OC" con la partida 23109-6 inyectada (RN-FIJ-038)
  Y muestra el mensaje confirmatorio MSG-FIJ-038

@HU-FIJ-014 @validation @negative
Escenario: Rechazo de sustento que excede el límite de 40 MB
  Dado que el gestor intenta cargar el archivo "expediente_pesado.zip" de 48 MB
  Cuando el componente uploader evalúa el tamaño
  Entonces bloquea la carga en la interfaz emitiendo MSG-FIJ-038C
```
