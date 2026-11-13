---
id: HU-MAS-049
title: "Consola de Consulta y Filtrado Multicriterio de Bolsas PEP CAPEX con Cálculo de Días Operativos"
epic: "Más Despliegue / Módulo Administrativo (Presupuesto)"
domain: mas_despliegue
bounded_context: presupuesto
parent_flow: "FLUJO-MAS-ADM-PRE-BOLSA-PEP"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-010"
  - "HU-MAS-021"
successor_stories:
  - "HU-MAS-050"
  - "HU-MAS-051"
  - "HU-MAS-052"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-016"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBoPep"
  permission_db_id: 320
  endpoint: "/filtroPepBolsa"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Angular Material Data Tables)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-049 -- Consola de Consulta y Filtrado Multicriterio de Bolsas PEP CAPEX con Cálculo de Días Operativos

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Presupuesto y Finanzas CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `presupuesto`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Ruta Legacy:** `/getBoPep` (Permiso DB: `320`) $\longrightarrow$ `/filtroPepBolsa`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la consola unificada de auditoría, monitoreo y filtrado multicriterio de **Bolsas Presupuestales PEP** para proyectos de inversión de capital (**CAPEX**) en Más Despliegue (`Plan Obra 2.1 / HubLean`). Cada bolsa presupuestal autoriza formalmente la imputación de gasto e inversión a nivel de Subproyecto, Estación técnica y Fase anual a partir de elementos WBS de SAP PS:
1. Permite a los analistas de GETEC y supervisores financieros consultar y filtrar dinámicamente las bolsas registradas mediante filtros en cascada de Proyecto, Subproyecto, elemento PEP 1 y PEP 2.
2. Despliega una grilla interactiva con las 12 columnas oficiales de auditoría presupuestal, calculando en tiempo real los **Días Operativos** restantes ($\text{Días Operativos} = \text{fecha\_programacion} - \text{CURRENT\_DATE}$) conforme a `RN-MAS-016`.
3. Ofrece alertas visuales semánticas: verde ($> 30$ días), ámbar ($\le 30$ días) y rojo ($\le 0$ días o vencida), permitiendo detectar bolsas próximas a caducar para gestionar extensiones presupuestales y prevenir quiebres de fondos en órdenes de compra.
4. Centraliza el punto de acceso para operaciones de alta unitaria (`HU-MAS-050`), importación masiva vía Excel (`HU-MAS-051`) e inactivación lógica (*Soft Delete*) de bolsas (`HU-MAS-052`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC / Supervisor Financiero CAPEX (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`).
* **Quiero:** Consultar y filtrar por Proyecto, Subproyecto, PEP 1 y PEP 2 el inventario de Bolsas PEP vigentes e inactivas, evaluando en una grilla interactiva sus combinatorias de estación, fase, tipo de área y días operativos restantes.
* **Para:** Monitorear la vigencia de las bolsas WBS de SAP antes de autorizar órdenes de compra, detectando riesgos de caducidad para gestionar extensiones presupuestales y evitar bloqueos en obras CAPEX.

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-049 @smoke @happy_path
Escenario: Consulta general exitosa de bolsas PEP CAPEX sin filtros restrictivos
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:bolsa_pep:read" accede a la consola de Bolsas PEP
  Cuando pulsa sobre el botón "Filtrar" sin seleccionar criterios específicos
  Entonces el sistema consulta las bolsas registradas en "bolsa_pep"
  Y renderiza la grilla de resultados con las 12 columnas oficiales de auditoría
  Y calcula en tiempo real los días operativos restantes para cada bolsa respecto a la fecha actual
  Y despliega el mensaje de éxito "MSG-MAS-SUC-049"

@HU-MAS-049 @happy_path @cascade_filter
Escenario: Filtrado en cascada de Subproyectos al seleccionar un Proyecto
  Dado que el usuario se encuentra en la consola de Bolsas PEP
  Cuando selecciona el proyecto "PLAN MOVIL 2026" en el selector "cboFiltroProyecto"
  Entonces el sistema dispara la consulta dependiente de subproyectos
  Y puebla reactivamente el selector "cboFiltroSubproyecto" con los subproyectos pertenecientes a dicho proyecto

@HU-MAS-049 @business_rule @expired_alert
Escenario: Detección y resaltado visual de bolsas PEP vencidas
  Dado que una bolsa PEP cuenta con una fecha de programación anterior a la fecha actual
  Cuando la grilla de datos renderiza el registro
  Entonces calcula un valor de días operativos menor o igual a cero
  Y resalta la celda en color rojo de advertencia indicando caducidad de vigencia según "RN-MAS-016"

@HU-MAS-049 @security @unauthorized
Escenario: Intento de consulta de bolsas PEP sin permisos autorizados
  Dado que un usuario sin el scope "mas_despliegue:presupuesto:bolsa_pep:read" intenta acceder a la consola
  Cuando el enrutador o el backend evalúa la petición
  Entonces responde con código HTTP 403 Forbidden
  Y redirige a la pantalla de acceso denegado mostrando el mensaje "MSG-MAS-PEP-002"
```

---

## 3. Reglas de Negocio y Validaciones (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La Bolsa PEP aplica exclusivamente a proyectos de inversión (**CAPEX**). La estructura responde a códigos WBS de SAP PS y no puede utilizarse para gastos corrientes. | Clasificación Presupuestal |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales PEP | Toda orden de compra CAPEX debe imputarse obligatoriamente a una bolsa PEP activa (`estado = 1`), con fecha de programación vigente y cuyo tipo de área coincida con la naturaleza del requerimiento. | Control Presupuestal Bloqueante |
| `RN-MAS-016` | Control de Días Operativos y Vencimiento | El sistema calcula en caliente: $\text{Días Operativos} = \text{fecha\_programacion} - \text{CURRENT\_DATE}$. Las bolsas con días operativos $\le 0$ quedan bloqueadas para nuevas órdenes de compra. | Control Temporal / Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | La consulta refleja de forma transparente la fecha y usuario de registro original, así como la trazabilidad de cancelación en bolsas inactivadas. | Trazabilidad y Auditoría |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y posesión formal del scope `mas_despliegue:presupuesto:bolsa_pep:read`. | Seguridad / Acceso |

### Mensajería Oficial del Sistema
* `MSG-MAS-SUC-049`: `"Bolsas PEP consultadas exitosamente. Se encontraron {total} registros."`
* `MSG-MAS-PEP-001`: `"Su sesión ha caducado, actualizar la página."`
* `MSG-MAS-PEP-002`: `"Acceso denegado: no cuenta con privilegios para administrar Bolsas PEP."`
* `MSG-MAS-ERR-001`: `"No se encontraron bolsas PEP para los criterios de búsqueda especificados."`

---

## 4. Especificación Técnica de Arquitectura Target

### 4.1 Contratos REST Target
* **Consulta Paginada:** `GET /api/v1/mas-despliegue/presupuesto/bolsas-pep?idProyecto={id}&idSubproyecto={id}&pep1={pep}&pep2={pep}&page=0&size=20&sort=fechaProgramacion,desc`
* **Catálogo Proyectos:** `GET /api/v1/mas-despliegue/presupuesto/bolsas-pep/proyectos`
* **Catálogo Subproyectos en Cascada:** `GET /api/v1/mas-despliegue/presupuesto/bolsas-pep/subproyectos?idProyecto={id}`
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:read')")`
* **Response Payload Paginado (`Page<BolsaPepResponseDto>` - HTTP 200 OK):**
  ```json
  {
    "content": [
      {
        "idBolsa": 1045,
        "proyectoDesc": "PLAN MOVIL 2026",
        "subProyectoDesc": "DESPLIEGUE 5G LIMA",
        "estacionDesc": "TORRE MOVIL",
        "faseDesc": "2026",
        "pep1": "P-00045612-01-01",
        "pep2": "P-00045612-01-02",
        "fechaProgramacion": "2026-12-31",
        "estado": 1,
        "estadoDesc": "ACTIVO",
        "diasOperativos": 50,
        "tipoPep": "MAT Y MO",
        "usuarioRegistro": "carlos.alvarado",
        "fechaRegistro": "2026-01-15T10:30:00Z"
      }
    ],
    "totalElements": 1,
    "totalPages": 1,
    "size": 20,
    "number": 0
  }
  ```

### 4.2 Query SQL Optimizado en Aurora PostgreSQL
```sql
SELECT 
    b.id_bolsa,
    p.proyecto_desc,
    s.subproyecto_desc,
    e.estacion_desc,
    f.fase_desc,
    b.pep1,
    b.pep2,
    b.fecha_programacion,
    b.estado,
    (b.fecha_programacion - CURRENT_DATE) AS dias_operativos,
    b.tipo_pep,
    b.usuario_registro,
    b.fecha_registro
FROM bolsa_pep b
INNER JOIN subproyecto s ON b.id_subproyecto = s.id_subproyecto
INNER JOIN proyecto p ON s.id_proyecto = p.id_proyecto
INNER JOIN fase f ON b.id_fase = f.id_fase
INNER JOIN estacion e ON b.id_estacion = e.id_estacion
WHERE (:idProyecto IS NULL OR p.id_proyecto = :idProyecto)
  AND (:idSubproyecto IS NULL OR s.id_subproyecto = :idSubproyecto)
  AND (:pep1 IS NULL OR b.pep1 ILIKE CONCAT('%', :pep1, '%'))
  AND (:pep2 IS NULL OR b.pep2 ILIKE CONCAT('%', :pep2, '%'))
ORDER BY b.fecha_programacion DESC;
```

---

## 5. Matriz de Trazabilidad y Dependencias

| Código | Tipo | Relación | Descripción del Impacto |
|---|---|---|---|
| [`HU-MAS-010`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-010/HU-MAS-010.md) | Historia Prerrequisito | Insumo Estructural | Provee el modelo base de configuración y datos maestros de Más Despliegue. |
| [`HU-MAS-021`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md) | Historia Prerrequisito | Catálogo Técnico | Provee catálogos de estaciones técnicas y subproyectos móviles. |
| [`HU-MAS-050`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-050/HU-MAS-050.md) | Historia Sucesora | Acción en Consola | Registro interactivo unitario de Bolsa PEP con asignación múltiple. |
| [`HU-MAS-051`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-051/HU-MAS-051.md) | Historia Sucesora | Acción en Consola | Importación y procesamiento batch masivo de Bolsas PEP vía Excel. |
| [`HU-MAS-052`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-052/HU-MAS-052.md) | Historia Sucesora | Acción en Consola | Inactivación lógica y Soft Delete de Bolsa PEP desde la grilla. |
| [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md) | Proceso de Negocio | Origen Arquitectónico | Define la Capacidad 1 de consulta multicriterio de bolsas PEP. |

