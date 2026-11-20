---
id: "HU-MAS-077"
title: "Búsqueda Reactiva y Verificación de Disponibilidad Operativa de Elementos PEP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/pep_disponibles.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-076"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mPepOrigen"
  permission_db_id: 319
  endpoint: "/ajaxPepOrigenBusqueda"
target_architecture:
  frontend: "Angular 18+ (Autocomplete / Reactive Debounce Search Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+ Virtual Threads)"
status: Validado_Funcional
priority: "Low"
estimate_story_points: 6.00
effort_hours:
  backend: 8.00
  frontend: 2.00
  qa: 4.00
  total: 20.00
assigned_to: "Carlos Alvarado"
---

# HU-MAS-077: Búsqueda Reactiva y Verificación de Disponibilidad Operativa de Elementos PEP

## 1. Resumen Ejecutivo y Metadatos de Negocio

La presente Historia de Usuario formaliza la digitalización del componente de búsqueda asíncrona y reactiva de elementos PEP 1 origen SAP Project System (WBS). Este mecanismo optimiza la localización de códigos presupuestales en la consola de disponibilidad (`HU-MAS-076`), integrando autocompletado en tiempo real con debounce (`300 ms`), evaluación instantánea de fondos temporales disponibles y clasificación de aptitud operativa según las reglas de gobernanza presupuestal CAPEX de Telefónica del Perú.

```mermaid
flowchart LR
    subgraph S1 ["1. Captura Reactiva"]
        A["Operador digita &gt;= 3 caracteres<br>en txtBuscadorPepOrigen"] --> B["Debounce 300 ms<br>distinctUntilChanged()"]
    end
    subgraph S2 ["2. Backend Query"]
        B --> C["GET /pep-origen/buscar?query=...<br>Búsqueda Trigram en Aurora"]
    end
    subgraph S3 ["3. Evaluación Semántica"]
        C --> D{"Situación == LIBERADO<br>&amp;&amp; Saldo &gt; 0?"}
        D -- Sí --> E["Badge DISPONIBLE<br>Elegible para Bolsa"]
        D -- No --> F["Badge NO DISPONIBLE<br>Bloqueado o Sin Fondos"]
    end
    subgraph S4 ["4. Selección y Filtro"]
        E --> G["Selección de PEP<br>Propaga filtro a consola"]
        F --> G
    end
```

---

## 2. Definición del Requerimiento Funcional

- **Como:** Gestor Integratel (Despliegue) / Analista GETEC (Finanzas).
- **Quiero:** Realizar búsquedas asíncronas en tiempo real mediante un cuadro de texto reactivo con autocompletado y debounce por código PEP 1 o PEP 2, verificando al instante la existencia, vigencia operativa y saldo temporal remanente del elemento consultado.
- **Para:** Agilizar la localización y validación inmediata de elementos PEP durante la planificación operativa o asignación de fondos a bolsas presupuestales, evitando consultas manuales masivas y previniendo errores de tipeo o selección de elementos bloqueados.

---

## 3. Matriz de Trazabilidad de Reglas de Negocio

| Código Regla | Nombre de Regla | Impacto Operativo y Comportamiento del Sistema |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La búsqueda y autocompletado opera exclusivamente sobre el catálogo de elementos PEP vinculados a inversión de capital (CAPEX). |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Aptitud de PEP | El panel de autocompletado califica un PEP como apto para constituir bolsas únicamente si su situación es `LIBERADO` y su monto temporal es estrictamente mayor a cero (`> 0.00`). |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal en Tiempo Real | La consulta asíncrona verifica en tiempo real la consistencia del saldo temporal contra la base sincronizada de SAP PS para prevenir sobregiros. |
| `RN-GLO-001` | Auditoría Inmutable | Cada consulta de búsqueda relevante registra en los logs estructurados el timestamp, IP y usuario ejecutor. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Se valida obligatoriamente la posesión del scope `mas_despliegue:presupuesto:pep_origen:read`. |

---

## 4. Criterios de Aceptación BDD (Gherkin Nuclear)

```gherkin
@HU-MAS-077 @smoke @happy_path
Escenario: Búsqueda reactiva exitosa de elemento PEP por código WBS
  Dado que el operador con rol "ROLE_GESTOR_INTEGRATEL" y scope "mas_despliegue:presupuesto:pep_origen:read" está autenticado
  Cuando digita "P-2026-001" en el campo "txtBuscadorPepOrigen"
  Entonces el sistema espera 300 ms de inactividad
  Y activa el spinner "spnBuscandoPep" mientras consulta al backend Genesis
  Y despliega el panel "pnlResultadosBusquedaPep" con las coincidencias encontradas
  Y muestra la tarjeta "crdItemPepResultado" con el código "P-2026-001", saldo temporal y situación "LIBERADO"

@HU-MAS-077 @happy_path @selection
Escenario: Selección de PEP coincidente y actualización contextual
  Dado que el panel de autocompletado muestra el PEP "P-2026-001-01" en estado LIBERADO con saldo disponible
  Cuando el operador hace clic en dicha opción
  Entonces el sistema cierra el panel de autocompletado
  Y propaga el filtro a la grilla principal de la consola
  Y emite la notificación toast "MSG-MAS-SUC-077" informando la disponibilidad del PEP

@HU-MAS-077 @negative @not_found
Escenario: Búsqueda sin coincidencias en SAP WBS
  Dado que el operador ingresa un código inexistente "P-9999-INEXISTENTE"
  Cuando transcurre el tiempo de debounce
  Entonces el sistema responde HTTP 404 Not Found
  Y el panel de autocompletado muestra la etiqueta informativa "lblMensajeSinResultados" con el texto oficial "MSG-MAS-ERR-077"

@HU-MAS-077 @alternative @clear
Escenario: Limpieza del campo de búsqueda reactiva
  Dado que el usuario tiene ingresada una cadena de texto en el buscador y el panel de resultados visible
  Cuando hace clic en el botón "btnLimpiarBusquedaPep" o borra el texto
  Entonces el cuadro de texto se vacía
  Y el panel de resultados se cierra inmediatamente
  Y la grilla principal restaura la vista sin filtros
```

---

## 5. Diseño y Consideraciones Técnicas Principales

- **Endpoint To-Be:** `GET /api/v1/mas-despliegue/presupuesto/pep-origen/buscar?query={query}&limite=20`.
- **Stack:** Spring Boot 3.3.x (Java 21 LTS con Virtual Threads), Angular 18+ con componentes reactivos Standalone y operadores RxJS (`debounceTime(300)`, `distinctUntilChanged`, `switchMap`).
- **Base de Datos:** Amazon Aurora PostgreSQL 16 sobre la tabla `presupuesto.sap_detalle`, optimizado con índice GiST/GIN Trigram (`pg_trgm`) sobre la columna `pep1`.
- **Seguridad:** OAuth2 Bearer JWT con validación del scope `mas_despliegue:presupuesto:pep_origen:read`.
- **Observabilidad:** Métrica Micrometer `presupuesto_pep_origen_search_duration` y logging estructurado JSON con correlación `traceId`.

