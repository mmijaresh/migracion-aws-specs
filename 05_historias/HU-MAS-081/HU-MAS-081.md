---
id: "HU-MAS-081"
title: "Registro Unitario Interactivo de Asignación Cuádrupla Promotor-Línea-Proveedor"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-PROV"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/presupuesto.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-080"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getMantLineaOpexProveedor"
  permission_db_id: 344
  endpoint: "/saveLineaOpexProveedor"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Reactive Form / Cascading Selectors)"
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

# HU-MAS-081: Registro Unitario Interactivo de Asignación Cuádrupla Promotor-Línea-Proveedor

## 1. Resumen Ejecutivo y Metadatos de Negocio

La presente Historia de Usuario formaliza la digitalización del flujo de alta unitaria e interactiva para la asignación de **Líneas de Gasto Operativo (OPEX) por Empresa Colaboradora** (módulo legacy `getMantLineaOpexProveedor`, acción `/saveLineaOpexProveedor`). Mediante un diálogo modal reactivo con selectores en cascada, el personal de Finanzas (GETEC) vincula formalmente una contrata homologada con su Promotor institucional, Línea OPEX de origen y sub-línea autorizada, validando la unicidad de la cuádrupla contractual y habilitando el consumo presupuestal en órdenes de compra.

```mermaid
flowchart LR
    subgraph S1 ["1. Apertura Modal"]
        A["Click en 'Registrar Asignación'<br>desde HU-MAS-080"] --> B["Carga Catálogos Iniciales<br>Promotores, Líneas Origen, Contratas"]
    end
    subgraph S2 ["2. Cascada Reactiva"]
        B --> C["Selección de Empresa Colaboradora"]
        C --> D["GET /combo-sublineas?idProveedor=...<br>Habilita cboModalLineaProv"]
    end
    subgraph S3 ["3. Validación y Confirmación"]
        D --> E{"¿Formulario Válido?<br>(4 campos completos)"}
        E -- Sí --> F["dlgConfirmarAltaAsignacion<br>MSG-MAS-CNF-081"]
        E -- No --> G["Botón Guardar Deshabilitado"]
    end
    subgraph S4 ["4. Persistencia y Cierre"]
        F --> H["POST /linea-opex-proveedor<br>Valida unicidad y persiste estado ACTIVO"]
        H --> I["Toast MSG-MAS-SUC-081<br>Refresco de Grilla HU-MAS-080"]
    end
```

---

## 2. Definición del Requerimiento Funcional

- **Como:** Analista GETEC (Finanzas) / Supervisor de Finanzas.
- **Quiero:** Vincular de manera unitaria y guiada una Empresa Colaboradora homologada a una Línea OPEX específica, seleccionando interactivamente el Promotor, la Línea OPEX de origen y la sub-línea autorizada a la contrata con validación en cascada y confirmación transaccional.
- **Para:** Garantizar la estricta concordancia contractual y presupuestaria en el gasto operativo, habilitando a la contrata para recibir órdenes de compra bajo un techo presupuestal formalmente autorizado.

---

## 3. Matriz de Trazabilidad de Reglas de Negocio

| Código Regla | Nombre de Regla | Impacto Operativo y Comportamiento del Sistema |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La asignación unitaria aplica exclusivamente a presupuestos operativos (**OPEX**) sin admitir estructuras de inversión de capital. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Vigencia de Contrato Marco | La Empresa Colaboradora debe poseer contrato marco vigente y encontrarse en estado activo en el maestro de contratistas. |
| `RN-GLO-001` | Auditoría Inmutable | El registro en `lineaopex_proveedor` almacena automáticamente `id_usuario_registro` y `fecha_registro` del servidor. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:linea_opex_proveedor:create`. |

---

## 4. Criterios de Aceptación BDD (Gherkin Nuclear)

```gherkin
@HU-MAS-081 @smoke @happy_path @create
Escenario: Registro unitario exitoso de asignación de Línea OPEX Proveedor
  Dado que el operador con rol "ROLE_ANALISTA_GETEC" abrió el modal "mdlAddLineaOpexProv"
  Cuando selecciona el promotor "TELEFÓNICA DEL PERÚ" en "cboModalPromotor"
  Y selecciona la línea origen "LINEA OPEX MÓVIL 2026" en "cboModalLineaOrigen"
  Y selecciona la contrata "COBRA PERÚ S.A." en "cboModalProveedor"
  Y reactivamente se cargan y selecciona la sub-línea "INSTALACIONES PLANTA INTERNA" en "cboModalLineaProv"
  Y presiona el botón "btnGuardarAsignacion"
  Y confirma la acción en el diálogo "dlgConfirmarAltaAsignacion"
  Entonces el sistema valida la no existencia previa de la tupla
  Y persiste el nuevo registro en la entidad "lineaopex_proveedor" con estado "ACTIVO"
  Y cierra el diálogo modal
  Y muestra la notificación toast de éxito "MSG-MAS-SUC-081"
  Y la consola principal refresca la grilla mostrando la nueva asignación registrada

@HU-MAS-081 @happy_path @cascade
Escenario: Carga reactiva en cascada de sub-líneas autorizadas por proveedor
  Dado que el operador tiene abierto el formulario en "mdlAddLineaOpexProv"
  Y el selector "cboModalLineaProv" se encuentra inicialmente deshabilitado
  Cuando el operador selecciona una Empresa Colaboradora en "cboModalProveedor"
  Entonces el sistema despliega el indicador "spnCargandoSublineas"
  Y realiza la petición al catálogo de sub-líneas de dicha contrata
  Y habilita el control "cboModalLineaProv" poblando las opciones disponibles asociadas

@HU-MAS-081 @negative @validation
Escenario: Bloqueo de guardado ante omisión de campos requeridos
  Dado que el operador abrió el modal de alta
  Cuando intenta pulsar "btnGuardarAsignacion" sin haber completado los 4 selectores obligatorios
  Entonces el botón de guardado permanece deshabilitado
  Y los selectores vacíos se resaltan con borde de error y mensaje de campo obligatorio

@HU-MAS-081 @negative @duplicate
Escenario: Detección y rechazo de asignación cuádrupla duplicada
  Dado que ya existe en el sistema una asignación activa para el Promotor "1", Línea Origen "10", Contrata "5" y Línea Prov "20"
  Cuando el analista intenta registrar nuevamente exactamente la misma cuádrupla y confirma el guardado
  Entonces el backend detecta el conflicto de unicidad
  Y responde con código HTTP 409 Conflict y el mensaje "MSG-MAS-PRV-009"
  Y el modal permanece abierto permitiendo al usuario corregir los valores sin perder los datos ingresados
```

---

## 5. Diseño y Consideraciones Técnicas Principales

- **Endpoints To-Be:**
  - `POST /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor`: Registro transaccional de la asignación cuádrupla con validación de no duplicidad (`HTTP 409 Conflict`).
  - `GET /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/combo-sublineas?idProveedor={id}`: Carga reactiva de sub-líneas autorizadas para la contrata.
- **Stack:** Spring Boot 3.3.x (Java 21 LTS con Virtual Threads), Angular 18+ (`MatDialog`, `ReactiveFormsModule`, RxJS `switchMap`).
- **Persistencia:** Amazon Aurora PostgreSQL 16 sobre la tabla `presupuesto.lineaopex_proveedor` con restricción de unicidad `uq_lineaopex_prov_cuadrupla`.
- **Seguridad:** OAuth2 Bearer JWT con validación del scope `mas_despliegue:presupuesto:linea_opex_proveedor:create`.
- **Observabilidad:** Métrica Micrometer `presupuesto_linea_opex_prov_create_total` y log estructurado JSON con correlación `traceId`.

