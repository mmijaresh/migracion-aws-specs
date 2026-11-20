---
id: "HU-MAS-078"
title: "Consola y Mantenimiento de la Matriz Relacional PEP 2 y Grafo de Operación SAP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-SPG"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/subproyecto_pep_grafo.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-017"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mspg"
  permission_db_id: 319
  endpoint: "/mspg"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Reactive Form Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+ Virtual Threads)"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 8.00
effort_hours:
  backend: 10.00
  frontend: 2.00
  qa: 4.00
  total: 24.00
assigned_to: "Carlos Alvarado"
---

# HU-MAS-078: Consola y Mantenimiento de la Matriz Relacional PEP 2 y Grafo de Operación SAP

## 1. Resumen Ejecutivo y Metadatos de Negocio

La presente Historia de Usuario formaliza la digitalización y gobierno de la consola de mantenimiento para la matriz relacional entre elementos de posición secundaria de inversión (**PEP 2**) y números de **Grafo de Operación SAP WBS** (módulo legacy `mspg`). Esta vinculación asegura que las obras móviles e Itemplans CAPEX de Más Despliegue imputen sus costos y órdenes de compra en la operación técnica precisa dentro del módulo Project System (PS) de SAP ERP.

```mermaid
flowchart LR
    subgraph S1 ["1. Navegación y Filtros"]
        A["Acceso a /mspg<br>Pestaña tabPepGrafo"] --> B["Filtrado por PEP 2<br>o Grafo de Operación"]
    end
    subgraph S2 ["2. Grilla Operativa"]
        B --> C["tblPepGrafo<br>NRO | PEP 2 | GRAFO | ACCIONES"]
    end
    subgraph S3 ["3. Mantenimiento Modal"]
        C --> D{"Acción:<br>Alta o Edición"}
        D -- Alta --> E["mdlAddPepGrafo (Creación)<br>Valida RN-MAS-017 (3 dígitos)"]
        D -- Edición --> F["mdlAddPepGrafo (Edición)<br>Actualiza Grafo SAP"]
    end
    subgraph S4 ["4. Persistencia y Auditoría"]
        E --> G["Confirmación dlgConfirmarPepGrafo<br>Persistencia en pep2_grafo"]
        F --> G
        G --> H["Toast MSG-MAS-SUC-078<br>Refresco de Grilla"]
    end
```

---

## 2. Definición del Requerimiento Funcional

- **Como:** Gestor Integratel (Despliegue) / Analista GETEC (Finanzas).
- **Quiero:** Consultar en una grilla tabular interactiva la matriz relacional entre elementos PEP 2 y números de Grafo de Operación SAP WBS, disponer de la vista de parametrización PEP 1 por subproyecto, y registrar o actualizar las vinculaciones mediante un diálogo modal.
- **Para:** Garantizar la correcta alineación entre la estructura técnica de subproyectos y la estructura de grafos de red en SAP PS, asegurando que las órdenes de compra emitidas sobre obras móviles se liquiden en la operación exacta correspondiente.

---

## 3. Matriz de Trazabilidad de Reglas de Negocio

| Código Regla | Nombre de Regla | Impacto Operativo y Comportamiento del Sistema |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La matriz relacional gobierna exclusivamente obras de capitalización de infraestructura móvil (CAPEX). |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Estructuras WBS | El elemento PEP 2 debe subordinarse a un elemento PEP 1 activo y válido dentro del catálogo financiero. |
| `RN-MAS-017` | Inicialización del Correlativo Base PEP 2 (001) | La terminación del correlativo de la posición secundaria PEP 2 debe respetar estrictamente el formato de 3 dígitos con relleno de ceros a la izquierda (ej. `001`, `002`), bloqueando registros con formatos anómalos. |
| `RN-GLO-001` | Auditoría Inmutable | Todo alta o actualización registra usuario de modificación (`id_usuario_registro`) y timestamp del servidor. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión de los scopes `mas_despliegue:presupuesto:pep_grafo:read` o `:write`. |

---

## 4. Criterios de Aceptación BDD (Gherkin Nuclear)

```gherkin
@HU-MAS-078 @smoke @happy_path
Escenario: Consulta general exitosa de la matriz PEP 2 y Grafo SAP
  Dado que el operador con rol "ROLE_GESTOR_INTEGRATEL" y scope "mas_despliegue:presupuesto:pep_grafo:read" está autenticado
  Cuando accede a la ruta "/presupuesto/subproyecto-pep-grafo"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblPepGrafo" con las asociaciones vigentes
  Y muestra las columnas NRO, PEP 2, GRAFO SAP y ACCIÓN

@HU-MAS-078 @happy_path @create
Escenario: Registro exitoso de nueva relación PEP 2 y Grafo de Operación SAP
  Dado que el operador abrió el modal "mdlAddPepGrafo" en modo creación
  Cuando ingresa el código "P-2026-001-01-001" en "txtModalPep2"
  Y escribe el número de grafo "4000889911" en "txtModalGrafoSap"
  Y presiona el botón "btnGuardarPepGrafo"
  Y confirma la operación en el diálogo "dlgConfirmarPepGrafo"
  Entonces el sistema valida el formato de 3 dígitos del correlativo PEP 2 según "RN-MAS-017"
  Y persiste el registro en la entidad "pep2_grafo"
  Y cierra el diálogo modal
  Y muestra la notificación toast de éxito "MSG-MAS-SUC-078"
  Y actualiza la grilla reflejando la nueva asociación registrada

@HU-MAS-078 @happy_path @update
Escenario: Actualización de número de Grafo SAP para un PEP 2 existente
  Dado que existe una asociación para el PEP 2 "P-2026-001-01-001" con grafo "4000111122"
  Cuando el operador pulsa el icono de edición en dicha fila
  Entonces se abre el modal "mdlAddPepGrafo" mostrando el PEP 2 en modo solo lectura
  Cuando actualiza el número de grafo a "4000999988" y confirma el formulario
  Entonces el sistema actualiza el registro en "pep2_grafo"
  Y cierra el modal y despliega la confirmación "MSG-MAS-SUC-078"
  Y la grilla muestra el nuevo número de grafo actualizado

@HU-MAS-078 @negative @validation
Escenario: Validación de formato estricto de correlativo PEP 2
  Dado que el usuario tiene abierto el formulario en el modal "mdlAddPepGrafo"
  Cuando ingresa un código PEP 2 que no termina en 3 dígitos numéricos o deja el grafo vacío
  Entonces el formulario marca los campos como inválidos
  Y muestra la alerta reactiva "MSG-MAS-ERR-078"
  Y el botón "btnGuardarPepGrafo" permanece deshabilitado
```

---

## 5. Diseño y Consideraciones Técnicas Principales

- **Endpoints To-Be:**
  - `GET /api/v1/mas-despliegue/presupuesto/pep-grafo`: Listado paginado con filtrado dinámico.
  - `POST /api/v1/mas-despliegue/presupuesto/pep-grafo`: Alta de vinculación con validación de unicidad y formato WBS (`RN-MAS-017`).
  - `PUT /api/v1/mas-despliegue/presupuesto/pep-grafo/{idPep2Grafo}`: Modificación del número de grafo para el PEP 2.
  - `GET /api/v1/mas-despliegue/presupuesto/pep1-subproyecto`: Auditoría de asignación PEP 1 por Subproyecto.
- **Stack:** Spring Boot 3.3.x (Java 21 LTS con Virtual Threads), Angular 18+ (Standalone Components, Signals y `MatDialog`).
- **Persistencia:** Amazon Aurora PostgreSQL 16 sobre la tabla `presupuesto.pep2_grafo` con restricción de unicidad (`uq_pep2_grafo`).
- **Seguridad:** OAuth2 Bearer JWT con scopes `mas_despliegue:presupuesto:pep_grafo:read` y `:write`.
- **Observabilidad:** Métricas Micrometer `presupuesto_pep_grafo_operaciones_total` y logs JSON con correlación `traceId`.

