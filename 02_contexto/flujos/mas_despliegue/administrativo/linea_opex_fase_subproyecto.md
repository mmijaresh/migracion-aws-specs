---
flow_id: "FLUJO-MAS-ADM-PRE-CONF-SUBPROY"
name: "Flujo Administrativo: Presupuesto - Conf. Línea OPEX SubProyecto"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-061"
    - "HU-MAS-062"
    - "HU-MAS-063"
    - "HU-MAS-064"
  antecessor_stories:
    - "HU-MAS-ADM-056"
  successor_stories:
    - "HU-MAS-ADM-009"
legacy_trace:
  route: "getLineaOpexFaseSubproyecto"
  permission_db_id: 319
  controller: "controllers/cf_linea_opex/C_lineaopex_fase_subproyecto.php"
  view: "views/vf_lineaopex/v_linea_opex_fase_subproyecto.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/js/js_linea_opex/jsLineaOpex.js"
    - "public/js/js_linea_opex/jsLineaOpexSubproyectoImport.js"
    - "public/js/js_servicios/jsImport.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Presupuesto - Conf. Línea OPEX SubProyecto

> **Identificador:** `FLUJO-MAS-ADM-PRE-CONF-SUBPROY`  
> **Propósito Operativo:** Administrar la configuración y enlace relacional entre los Subproyectos de Más Despliegue y las combinatorias de Línea OPEX por Fase y Combinatoria Contable. Este flujo garantiza que toda obra de Planta Interna o Despliegue creada bajo un subproyecto operativo herede automáticamente la línea de gasto operativo y las imputaciones contables autorizadas, permitiendo la asignación interactiva, la desvinculación controlada y la importación masiva vía plantillas Excel estructuradas.  
> **Ruta Legacy de Acceso:** `/getLineaOpexFaseSubproyecto` (Módulo Padre DB: `319` - *Presupuesto + Despliegues*) | Rutas Hermanas: `/ajaxSaveOpexLineaSubproyecto`, `/getLineaOpexFaseSubproyecto/delete`, `/linea-opex/subproyecto/import`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Establecer el vínculo normativo entre el subproyecto técnico y la fuente de financiamiento operativo en Más Despliegue (`Plan Obra 2.1 / HubLean`):

1. **CONSULTA DE VINCULACIONES VIGENTES (`/getLineaOpexFaseSubproyecto`):**
   * Grilla interactiva que despliega las relaciones registradas en `subproyecto_lineaopex_combinatoria`: Subproyecto, Línea OPEX, Fase Anual, CECO, Cuenta Contable y Área Funcional.
2. **ASOCIACIÓN UNITARIA SUBPROYECTO - LÍNEA OPEX (`/ajaxSaveOpexLineaSubproyecto`):**
   * Registro interactivo en modal de la terna: Subproyecto + Línea OPEX Fase + Combinatoria Contable, validando no-duplicidad.
3. **DESVINCULACIÓN CONTROLADA (`/getLineaOpexFaseSubproyecto/delete`):**
   * Eliminación o desvinculación lógica de la relación para impedir que futuras obras del subproyecto imputen sobre dicha línea presupuestaria.
4. **IMPORTACIÓN MASIVA EXCEL (`/linea-opex/subproyecto/import`):**
   * Carga en bloque mediante archivo estructurado (`.xlsx`), con validación contra catálogos maestros de subproyectos, líneas OPEX por fase y combinatorias activas.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Móvil Telefónica / Integratel | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta de Asociaciones Vigentes** | **A / R** | C | **S** (Valida Autenticación) |
| **2. Enlace Unitario de Subproyecto** | **A / R** | C | **R** (Valida Duplicidad y Registra) |
| **3. Carga Masiva Excel** | **A / R** | I | **R** (Procesa Lote contra Catálogos) |
| **4. Desvinculación de Relación** | **A / R** | I | **R** (Ejecuta Eliminación Lógica) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación de Sesión"]
        start_node(["🟢 Inicio: Acceso a Conf. Línea OPEX SubProyecto"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola: Grilla de Subproyectos y Líneas OPEX Asignadas"]
    end

    subgraph S2 ["2. Operaciones de Parametrización"]
        load_console --> user_action{"❓ ¿Acción Operativa?"}
        
        user_action -- "Asociar Subproyecto a Línea" --> open_modal_add["📋 Abrir Modal: Seleccionar Subproyecto, Línea Fase y Combinatoria"]
        open_modal_add --> submit_add["👆 Guardar: Invocar ajaxSaveOpexLineaSubproyecto"]
        submit_add --> persist_add["⚙️ Insertar Registro en subproyecto_lineaopex_combinatoria"]

        user_action -- "Desvincular Relación" --> click_delete["👆 Clic en Icono Eliminar de Fila"]
        click_delete --> confirm_del{"❓ ¿Confirmar Desvinculación?"}
        confirm_del -- "Sí" --> submit_del["⚙️ Invocar getLineaOpexFaseSubproyecto/delete"]

        user_action -- "Carga Masiva Excel" --> open_modal_import["📋 Abrir Modal Importación"]
        open_modal_import --> upload_file["📤 Subir Plantilla Excel Diligenciada"]
        upload_file --> submit_import["👆 Procesar: Invocar linea-opex/subproyecto/import"]
        submit_import --> persist_import["⚙️ Registrar Lote de Enlaces en Base de Datos"]
    end

    persist_add --> reload_grid["🔄 Actualizar Grilla data-table"]
    submit_del --> reload_grid
    persist_import --> reload_grid
    reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC (Finanzas)
    participant UI as Consola Web (/getLineaOpexFaseSubproyecto)
    participant Core as Backend HubLean (C_lineaopex_fase_subproyecto)
    participant ModelSub as m_linea_opex_fase_subproyecto
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getLineaOpexFaseSubproyecto
    UI->>Core: 2. GET /getLineaOpexFaseSubproyecto
    Core->>Core: 3. Validar sesión de usuario
    Core->>ModelSub: 4. Consulta relaciones activas
    ModelSub->>DB: 5. SELECT sobre subproyecto_lineaopex_combinatoria INNER JOIN subproyecto, lineaopex_fase, combinatoria_opex
    DB-->>ModelSub: 6. Dataset estructurado
    Core-->>UI: 7. Renderiza vista con grilla data-table
    Operador->>UI: 8. Clic en "Asignar Subproyecto", completa formulario y guarda
    UI->>Core: 9. POST /ajaxSaveOpexLineaSubproyecto (idSubProyecto, idLineaOpexFase, idCombinatoria)
    Core->>ModelSub: 10. saveTableOpex(datos)
    ModelSub->>DB: 11. INSERT INTO subproyecto_lineaopex_combinatoria VALUES (...)
    DB-->>ModelSub: 12. Confirmación
    Core-->>UI: 13. JSON { error: 0, msj: "Asociación registrada exitosamente." }
    UI->>UI: 14. Refresca grilla principal
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getLineaOpexFaseSubproyecto`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Asignar** | `#btnOpenAddModal` | Botón Modal | Texto: "Asignar Subproyecto" | Abre modal `#modalAddSubproyectoLinea`. |
| **Botón Carga Masiva** | `#btnImportSubproy` | Botón Modal | Texto: "Carga Masiva" | Abre modal `#modalImportSubproy`. |
| **Grilla de Asignaciones** | `#data-table` | Grilla Tabular | Registros activos | Columnas: `SUBPROYECTO`, `LÍNEA OPEX`, `FASE`, `CECO`, `CUENTA`, `ÁREA FUNCIONAL`, `ACCIÓN`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-CFS-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Subproyecto ya asociado a la línea | `MSG-MAS-CFS-002` | Clave duplicada | GESTIÓN GETEC | Bloqueo de registro | "El subproyecto ya se encuentra asociado a esta línea y combinatoria." |
| Falla en desvinculación | `MSG-MAS-CFS-003` | Error en delete | SISTEMA / HUBLEAN | Notificación de error | "Error al desvincular el subproyecto de la línea OPEX." |
| Inconsistencias en archivo Excel | `MSG-MAS-CFS-004` | Error en parser masivo | GESTIÓN GETEC | Reporte de observaciones | "No existe el subproyecto o línea en el catálogo maestro." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Excluyente OPEX):** Asocia subproyectos operativos a líneas de costo corrientes.
* **`RN-MAS-022` (Validación Presupuestal OPEX):** Al crearse o cotizarse una obra en Más Despliegue, el motor financiero audita si su subproyecto cuenta con una línea OPEX configurada en esta matriz; en caso contrario, bloquea la emisión de órdenes de compra.
* **`RN-GLO-001` y `RN-GLO-002`:** Auditoría inmutable de altas/bajas y autenticación RBAC.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta de Enlaces Subproyecto - Línea OPEX:** Monitoreo del mapeo contable de obras operativas.
* **Capacidad 2: Asignación Unitaria de Subproyecto:** Registro controlado con validación de no-duplicidad.
* **Capacidad 3: Procesamiento Masivo vía Excel:** Alta batch de enlaces entre subproyectos y combinatorias.
* **Capacidad 4: Desvinculación Controlada de Enlace:** Baja lógica o retiro de vigencia con auditoría inmutable.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Asociación Exitosa de Subproyecto a Línea OPEX:**
  * **Dado que** el analista de GETEC accede a `/getLineaOpexFaseSubproyecto`,
  * **Cuando** selecciona un subproyecto no vinculado, una línea de fase activa y una combinatoria válida y confirma el guardado,
  * **Entonces** el sistema persiste el enlace en `subproyecto_lineaopex_combinatoria` y habilita la cotización de obras sobre dicho subproyecto.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta de Enlaces Subproyecto - Línea OPEX** | `HU-MAS-061` | Consola de Consulta y Visualización de Enlaces Subproyecto - Línea OPEX | `presupuesto` | Consulta y Visualización | `04_borradores/HU-MAS-061/` (`Draft`) |
| **Capacidad 2: Asignación Unitaria de Subproyecto** | `HU-MAS-062` | Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable | `presupuesto` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-062/` (`Draft`) |
| **Capacidad 3: Procesamiento Masivo vía Excel** | `HU-MAS-063` | Importación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel | `presupuesto` | Carga Masiva / Procesamiento Batch | `04_borradores/HU-MAS-063/` (`Draft`) |
| **Capacidad 4: Desvinculación Controlada de Enlace** | `HU-MAS-064` | Desvinculación Controlada de Subproyecto y Línea OPEX con Auditoría Inmutable | `presupuesto` | Mutación / Soft Delete | `04_borradores/HU-MAS-064/` (`Draft`) |
