---
id: HU-MAS-001
title: "Especificación Funcional: Registro de Obra y Creación de Itemplan Dinámico en Más Despliegue"
domain: mas_despliegue
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-MAS-001 -- Especificación Funcional: Registro de Obra y Creación de Itemplan Dinámico en Más Despliegue

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `mas_despliegue` (Plan Obra 2.1 / Gestión de Obras Móviles)  
> **Módulo:** Gestión de Obras / Registro de Obra  
> **Estado:** Listo para Refinamiento y Planificación de Sprint (DoR Cumplido)  
> **Última Actualización:** 2026-09-17  

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Operador de Plan de Obras autenticado  
**Quiero** Registrar una nueva obra mediante un formulario dinámico de 4 secciones con dependencias condicionales interactivas  
**Para** Crear formalmente el Itemplan en estado `REGISTRADO` con código correlativo único de 12 caracteres y habilitar el ciclo de vida de la obra hacia cotización por la EECC asignada.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
El proceso de alta de obra (Itemplan) es el disparador central del despliegue de infraestructura móvil. Captura datos contextuales, contractuales, geográficos y presupuestarios de forma dinámica y validada para evitar errores en la cotización y emisión de órdenes de compra (OC) hacia SAP. El formulario debe ser reactivo: cada selección desencadena cambios en campos dependientes sin recargas de página.

### 2.2 Solución funcional y matriz de controles de pantalla

El formulario se organiza en **4 secciones dinámicas**:

#### Sección 1: Datos Generales

| Campo en Pantalla | Tipo de Control | Obligatorio | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Proyecto** | Selector desplegable | Sí | Selección del proyecto principal. Filtra los subproyectos disponibles en cadena. |
| **Subproyecto** | Selector dependiente | Sí | Depende del Proyecto. Al seleccionarse determina automáticamente el Tipo Presupuesto. |
| **Tipo Presupuesto** | Indicador de solo lectura | Sí (Sistema) | Se rellena automáticamente (CAPEX u OPEX) según el subproyecto seleccionado. Controla la visibilidad de la Sección 4. |
| **Fase** | Texto de solo lectura | Sí (Sistema) | Muestra el año actual (ej: 2026). No editable. |

#### Sección 2: Contratos y Proveedor

| Campo en Pantalla | Tipo de Control | Obligatorio | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Contrato Padre** | Selector desplegable | Sí | Contratos de alto nivel disponibles. |
| **Proveedor** | Selector desplegable | Sí | EECC asignada a la obra. Filtra los contratos marco disponibles. |
| **Contrato Marco** | Selector dependiente | Sí | Filtrado por el Proveedor seleccionado. Al elegir, carga automáticamente Vigencia y Moneda. |
| **Vigencia** | Indicador informativo | No (Display) | Rango de validez del contrato marco. Solo lectura. |
| **Tipo Moneda** | Indicador informativo | No (Display) | Moneda del contrato marco (USD, PEN). Solo lectura. |

#### Sección 3: Ubicación y Código de Sitio

| Campo en Pantalla | Tipo de Control | Obligatorio | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Código Sitio** | Texto con búsqueda (lupa) | Sí | El usuario digita el código y presiona Enter o el ícono de búsqueda. Valida contra Site Inventory. |
| **Nombre Estación** | Solo lectura (autocompletado) | Sí (Auto) | Se completa automáticamente al resolver el código de sitio. |
| **Departamento / Provincia / Distrito** | Solo lectura (autocompletado) | Sí (Auto) | Ubicación política autocompletada desde Site Inventory. |
| **Coordenadas (Lat/Long)** | Solo lectura (autocompletado) | Sí (Auto) | Coordenadas WGS84 del sitio autocompletadas. |
| **Mapa Interactivo** | Visor geográfico | No (Display) | Se centra automáticamente en las coordenadas con marcador visual del sitio. |
| **Propietario Infraestructura** | Solo lectura (autocompletado) | Sí (Auto) | Titular del predio/torre obtenido desde Site Inventory. |
| **OC Grupal?** | Casilla de verificación | No | Indica si la obra forma parte de una OC grupal consolidada. |
| **Ítem Plan Grupal** | Selector condicional | Condicional | Aparece y es obligatorio únicamente si "OC Grupal?" está marcado. |

#### Sección 4: Detalles y Presupuesto (Dinámico según Tipo)

| Campo | Tipo | Obligatorio | Visible si |
| :--- | :--- | :---: | :--- |
| **Descripción de Obra** | Texto multilínea | Sí | Siempre |
| **Fecha Prev. Ejecución** | Selector de fecha | Sí | Siempre (debe ser >= fecha actual) |
| **Requiere Hardware?** | Casilla de verificación | No | Siempre |
| **SISEGO, CECO/PEP, CUENTA, ÁREA FUNCIONAL, TIPO ESTUDIO, SEGMENTO, SERVICIO, VELOCIDAD** | 8 campos de texto | Sí | Solo si Tipo Presupuesto = OPEX |
| **PEP 1, PEP 2** | 2 campos de texto | Sí | Solo si Tipo Presupuesto = CAPEX |

### 2.3 Delimitación estricta de alcance
- **Dentro de alcance:** Captura y validación de datos del formulario, resolución de Código Sitio contra Site Inventory, generación del código correlativo de 12 caracteres, estado inicial `REGISTRADO`.
- **Fuera de alcance:** Cotización económica y carga de partidas por EECC (→ `HU-MAS-008`), validación y aprobación de cotización (HL-113), emisión de OC hacia SAP (HL-114/115).

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código | Nombre de la Regla | Tipo | Condición en esta Historia | Mensaje |
| :--- | :--- | :--- | :--- | :--- |
| `RN-MAS-001` | Campos Mandatorios Registro Obra | Bloqueante | 9 campos obligatorios deben estar completos al guardar | `MSG-MAS-001` |
| `RN-MAS-009` | Sanitización de Descripción | Validación | Trim automático; 10-500 caracteres; sin caracteres especiales no permitidos | `MSG-MAS-009` |
| `RN-MAS-010` | Imputación Presupuestaria OPEX/CAPEX | Contable | Bloques mutuamente excluyentes según Tipo Presupuesto | `MSG-MAS-010` |
| `RN-MAS-011` | Asociación a Itemplan Grupal | Jerarquía | Si OC Grupal marcado → Ítem Plan Grupal obligatorio | `MSG-MAS-011` |
| `RN-GLO-001` | Estado Inicial REGISTRADO | Auditoría | El Itemplan nace en estado REGISTRADO con código correlativo de 12 chars | — |
| `RN-GLO-002` | Control de Acceso RBAC | Seguridad | Rol `ROLE_GESTOR_INTEGRATEL` requerido | `MSG-ERR-001` |

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor en módulo +Despliegue"]) --> ClickNew["Hace clic en 'Registrar Nueva Obra'"]
    ClickNew --> SelectProject["Selecciona Proyecto → carga Subproyectos dependientes"]
    SelectProject --> SelectSub["Selecciona Subproyecto → determina Tipo Presupuesto (OPEX/CAPEX)"]
    SelectSub --> SelectContract["Completa Sección 2: Contrato Padre, Proveedor, Contrato Marco"]
    SelectContract --> SearchSite["Ingresa Código Sitio y presiona búsqueda"]
    SearchSite --> SiteCheck{"¿Código Sitio existe en Site Inventory?"}
    SiteCheck -- "No" --> ShowSiteError["Mostrar MSG-MAS-012: Sitio no encontrado"]
    ShowSiteError --> SearchSite
    SiteCheck -- "Sí" --> AutoFill["Autocompleta: Nombre, Dpto, Prov, Dist, Coords, Propietario, Mapa"]
    AutoFill --> FillDetails["Completa Sección 4: Descripción, Fecha, Bloque OPEX o CAPEX"]
    FillDetails --> BudgetCheck{"¿Tipo Presupuesto?"}
    BudgetCheck -- "OPEX" --> FillOpex["Completa los 8 campos operativos"]
    BudgetCheck -- "CAPEX" --> FillCapex["Completa PEP 1 y PEP 2"]
    FillOpex --> ClickSave["Presiona 'Guardar'"]
    FillCapex --> ClickSave
    ClickSave --> Validate{"¿Todos los campos válidos?"}
    Validate -- "No" --> ShowErrors["Mostrar mensajes de validación por campo"]
    ShowErrors --> FillDetails
    Validate -- "Sí" --> CheckCapacity{"¿Cupo disponible en fase activa?"}
    CheckCapacity -- "No" --> ShowCapacity["Mostrar MSG-MAS-014: Cupo agotado"]
    CheckCapacity -- "Sí" --> CreateItemplan["Crear Itemplan: estado REGISTRADO, código 12 chars"]
    CreateItemplan --> Success["Mostrar MSG-MAS-SUC-001: Obra registrada exitosamente"]
    Success --> End(["🔴 Obra disponible para cotización por EECC"])
```

---

## 5. Posibles Escenarios Operativos

- **Escenario 1 (Obra OPEX estándar):** El gestor selecciona un subproyecto OPEX, completa los 8 campos operativos, el sitio existe en Site Inventory y la obra se registra sin inconvenientes.
- **Escenario 2 (Obra CAPEX con OC Grupal):** El gestor activa "OC Grupal?", selecciona el Itemplan Madre correspondiente y completa PEP 1 y PEP 2 para una obra de inversión capitalizable.
- **Escenario 3 (Sitio inactivo):** El código de sitio ingresado existe en Site Inventory pero está en estado `INACTIVO`. El sistema bloquea el registro con el mensaje de error correspondiente.
- **Escenario 4 (Cupo agotado):** El subproyecto seleccionado ya alcanzó su cuota planificada de Itemplans para la fase activa 2026. El gestor debe contactar al administrador para ampliar el cupo.

---

## 6. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-MAS-001 @smoke @happy_path
Escenario: Registro exitoso de obra con presupuesto OPEX
  Dado que el usuario autenticado como Gestor Integratel accede al formulario de registro de obra
  Cuando completa todos los campos obligatorios incluyendo un Código Sitio válido y los 8 campos OPEX
  Y presiona el botón "Guardar"
  Entonces el sistema genera el código correlativo de 12 caracteres alfanumérico
  Y crea el Itemplan en estado "REGISTRADO"
  Y muestra el mensaje MSG-MAS-SUC-001

@HU-MAS-001 @dynamic
Escenario: Visibilidad dinámica del bloque presupuestal al seleccionar Subproyecto CAPEX
  Dado que el usuario selecciona un Subproyecto con Tipo Presupuesto "CAPEX"
  Entonces el sistema muestra únicamente los campos "PEP 1" y "PEP 2"
  Y oculta los 8 campos del bloque OPEX
```

---

## 7. Evidencias Visuales y Referencias As-Is

- **Referencia 01:** Formulario As-Is en GESOSIS / Plan Obra 2.1 con 4 bloques: Datos Generales, Contratos, Ubicación Geográfica y Presupuesto (`assets/`).
- **Sistema Legacy:** GESOSIS / Plan de Obras. Módulo: `Registro Obra` / `Registro Obra Pin`.

---

## 8. Dependencias Funcionales

- **Dependencia Upstream:** Módulo de gestión de proyectos y subproyectos de Más Despliegue.
- **Dependencia Transversal:** `sites_inventory` (resolución de Código Sitio) y `usuarios` (autenticación de rol).
- **Habilitador para:** `HU-MAS-008` (Cotización de Obra por EECC).

---

## 9. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

- [x] Historia en lenguaje de negocio sin mención de entidades de base de datos o SQL.
- [x] Reglas de negocio catalogadas y vinculadas al SSOT oficial.
- [x] Diagrama de flujo modelado en Mermaid nativo conforme a reglas poka-yoke.
- [x] Criterios BDD cubriendo happy path, validaciones y condicionales dinámicos.
- [x] Exclusiones de alcance documentadas explícitamente.
