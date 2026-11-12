---
id: "HU-FIJ-255"
title: "Despliegue de Modal y Resolución Territorial de Central y EECC"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-REGINDPI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/registro_individual_planta_interna.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-036"
  - "RN-FIJ-037"
legacy_reference:
  route_standard: "/regindPI"
  route_no_zonal: "/regindPI?zona=true"
  permission_db_id_standard: 92
  permission_db_id_no_zonal: "REF-604"
  endpoint: "controllers/cf_plan_obra/C_planobra_pi.php::getEECCPI"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-255`  
> **Flujo Origen:** `FL-FIJ-RT-REGINDPI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-255` (✅ Entregado)
* **Título de la Historia:** Despliegue de Modal y Resolución Territorial de Central y EECC (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Registro Obra PIN (`/regindPI` y `/regindPI?zona=true`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 92 en modo estándar o REF-604 en modo especial sin restricción de zona) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la consola de Registro de Obra PIN, pulsar el botón principal "AGREGAR PLAN OBRA", desplegar la ventana modal interactiva, seleccionar el Proyecto PIN y su Subproyecto dependiente, y seleccionar la Central técnica desde el catálogo maestro de 935 sitios, de modo que el sistema autcomplete automáticamente la Zonal geográfica (en modo solo lectura) y gestione la asignación de Empresa Colaboradora (EECC) según la modalidad operativa del usuario (bloqueada con la contrata natural en modo estándar, o desbloqueada para libre selección nacional en modo sin restricción de zona), (✅ Entregado)
* **Valor / Beneficio (Para):** Asegurar la correcta asignación territorial y contractual de las obras de Planta Interna según las políticas corporativas de TDP, evitando asignaciones erróneas de contratas en zonas fuera de su cobertura homologada. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

El acceso a esta funcionalidad se rige estrictamente por la matriz de gobernanza territorial y está reservado a personal técnico interno de Telefónica del Perú (TDP). Las contratas EECC no tienen acceso a este formulario de creación inicial.

#### A. Modalidad Estándar (Permiso DB ID 92 - "Registro Obra PIN"):
* **Roles RBAC Autorizados (16 perfiles TDP):**
  * `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`, scope `fija:pin:gestor`): Gestor titular de Planta Interna.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:pin:gestor`): Gestor territorial de obras.
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor de redes de transporte y conmutación.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Jefatura de Despliegue de Red Fija.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte operativo de despliegue.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:pin:soporte`): Soporte de ingeniería.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Jefatura de Territorio.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:ti`): Soporte TI central.
  * `DESPLIEGUE_APAGADOS_GESTOR` (ID `104`, scope `fija:redes:gestor`): Gestor de desmontajes y adecuación de cabeceras.
  * `MAYORISTA_GESTOR` (ID `113`, scope `fija:mayorista:gestor`): Gestor de compartición mayorista.
  * `OYM_NORORIENTE_GESTOR` (ID `115`, scope `fija:oym:gestor`): Gestor de O&M zonal.
  * `CALIDAD_BUCLE_GESTOR` (ID `154`, scope `fija:calidad:gestor`): Auditor de calidad.
  * `CALIDAD_SBEFLM_GESTOR` (ID `155`, scope `fija:calidad:gestor`): Auditor SBEFLM.
  * `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`, scope `fija:calidad:aprobador`): Aprobador de calidad de bucle.
  * `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`, scope `fija:calidad:aprobador`): Aprobador de calidad SBEFLM.
  * `CALIDAD_JEFE` (ID `158`, scope `fija:jefe:aprobador`): Jefatura de Calidad.

#### B. Modalidad Sin Restricción de Zona (Permiso Ref REF-604 - "Registro Obra PIN (Sin Rest. Zona)"):
* **Roles RBAC Autorizados (9 perfiles TDP con atribución especial de bypass territorial):**
  * `DESPLIEGUE_REDES_JEFE` (ID `119`), `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `DESPLIEGUE_SOPORTE` (ID `106`), `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `TI_SOPORTE` (ID `149`), `DESPLIEGUE_REDES_GESTOR` (ID `110`), `DESPLIEGUE_APAGADOS_GESTOR` (ID `104`), `MAYORISTA_GESTOR` (ID `113`), `OYM_NORORIENTE_GESTOR` (ID `115`).
* **Segregación de Funciones (SoD):** Todo intento de acceso por contratistas EECC (`CONTRATISTA_EECC`, ID `123`) es bloqueado de inmediato con respuesta HTTP 403 Forbidden (`MSG-SEC-001`).

---

## 2. Contexto de Negocio y Reglas Aplicables

### 2.1 Resumen Operativo y Flujo de Negocio
1. El Gestor accede a la vista base `/regindPI` y hace clic en el botón destacado "AGREGAR PLAN OBRA" (`#btnOpenModalAdd`).
2. El sistema despliega la ventana modal interactiva `#modalRegistrarPlanobra` cargando asíncronamente los proyectos activos clasificados como Planta Interna (`idTipoPlanta = 2`).
3. El usuario selecciona el Proyecto PIN deseado; el selector de Subproyecto se actualiza reactivamente con los subproyectos asociados a dicho proyecto.
4. El usuario selecciona el Subproyecto dependiente.
5. El usuario selecciona la Central / MDF técnica desde el catálogo maestro de 935 sitios (`fija_catalogo_centrales.csv`).
6. Al elegir la central, el frontend ejecuta la cascada determinística (`RN-FIJ-036`):
   * Resuelve y autocompleta el campo Zonal (ej. "AREQUIPA", "LIMA ESTE") dejándolo en modo solo lectura (`ReadOnly`).
   * Evalúa la modalidad operativa del usuario (`RN-FIJ-037`):
     - **Modalidad Estándar (`/regindPI`):** Autocompleta y bloquea la Empresa Colaboradora con la EECC natural asignada a la central (ej. `DOMINION`, `COMFICA`, `LARI`, `TECHTRONIC`).
     - **Modalidad Sin Restricción de Zona (`/regindPI?zona=true`):** Deja el selector de EECC desbloqueado para que el Gestor pueda elegir libremente cualquier contrata homologada a nivel nacional.

### 2.2 Reglas de Negocio Vinculadas (SSOT)
* **`RN-GLO-001` (Control de Acceso RBAC):** Requiere sesión activa con Permiso DB ID `92` o `REF-604`.
* **`RN-GLO-002` (Auditoría y Trazabilidad Transaccional):** Toda selección y apertura de modal registra trazabilidad operativa; en caso de modalidad especial, se registrará el flag de excepción territorial en bitácora.
* **`RN-FIJ-001` (Tipología Exclusiva PIN):** Todo proyecto y subproyecto filtrado en el modal debe pertenecer de forma estricta a Planta Interna (`idTipoPlanta = 2`).
* **`RN-FIJ-036` (Cascada Reactiva Determinística Central -> Zonal y EECC):** La central seleccionada determina unívocamente la zonal técnica y la jefatura asociada.
* **`RN-FIJ-037` (Gobernanza Territorial de EECC):** Regula el comportamiento del selector de contrata según la ruta y permiso del usuario (bloqueado vs libre).
* **`MSG-FIJ-9203`:** Mensaje de validación: `"Seleccionar subproyecto"`.
* **`MSG-SEC-001`:** Alerta de seguridad para accesos no autorizados: `"Acceso denegado: Su perfil no cuenta con permisos para registrar obras de Planta Interna."`

---

## 3. Especificación de la Interfaz y Comportamiento (UI/UX)

### 3.1 Disposición Visual y Controles del Formulario (Wireframe Conceptual Markdown)

```text
+----------------------------------------------------------------------------------------------------------+
| MODULO: REGISTRO DE OBRA PLANTA INTERNA                                                [TDP Gestor] [X] |
+----------------------------------------------------------------------------------------------------------+
| Barra de Acceso Principal:                                                                               |
| [  AGREGAR PLAN OBRA  ] (#btnOpenModalAdd)                                                               |
+----------------------------------------------------------------------------------------------------------+
|                                                                                                          |
| [MODAL: AGREGAR PLAN OBRA] (#modalRegistrarPlanobra)                                                     |
| +------------------------------------------------------------------------------------------------------+ |
| | PROYECTO (*):           [ Seleccionar Proyecto PIN                        |v] (#cboProyecto)         | |
| | SUBPROYECTO (*):        [ Seleccionar Subproyecto dependiente             |v] (#cboSubproyecto)      | |
| | CENTRAL / MDF (*):      [ Seleccionar Central (935 sitios disponibles)    |v] (#cboCentral)          | |
| | ZONAL:                  [ AREQUIPA (Autocompletado ReadOnly)                ] (#txtZonal)            | |
| |                                                                                                      | |
| | EMPRESA COLABORADORA (*):                                                                            | |
| |   - En Modo Estándar:   [ DOMINION (Asignada automáticamente y Bloqueada)   ] (#cboEmpresaColab)     | |
| |   - En Modo Sin Zona:   [ Seleccionar EECC libre a nivel nacional         |v] (#cboEmpresaColab)     | |
| |                                                                                                      | |
| | (Continuación de campos técnicos en HU-FIJ-256...)                                                    | |
| +------------------------------------------------------------------------------------------------------+ |
+----------------------------------------------------------------------------------------------------------+
```

### 3.2 Catálogo de Componentes y Elementos de Interfaz

| ID Componente UI | Nombre Técnico | Tipo de Control | Estado Inicial | Regla de Interacción y Comportamiento |
| :--- | :--- | :--- | :--- | :--- |
| `btnOpenModalAdd` | Botón Agregar Plan Obra | Botón Primario (`btn`) | Habilitado | Al hacer clic, invoca la apertura del modal `#modalRegistrarPlanobra` y carga los catálogos base. |
| `mdlRegistrarPlanobra` | Modal Agregar Plan Obra | Ventana Modal (`mdl`) | Oculto | Contenedor interactivo del formulario de alta individual de obra PIN. |
| `cboProyecto` | Selector Proyecto PIN | Desplegable (`cbo`) | Habilitado | Muestra proyectos activos de Planta Interna (`idTipoPlanta = 2`). Al cambiar, actualiza `cboSubproyecto`. |
| `cboSubproyecto` | Selector Subproyecto | Desplegable (`cbo`) | Deshabilitado | Se activa al elegir proyecto. Carga reactivamente los subproyectos asociados al proyecto seleccionado. |
| `cboCentral` | Selector Central / MDF | Desplegable con búsqueda (`cbo`) | Habilitado | Catálogo maestro de 935 sitios. Al seleccionar una central, detona la resolución de `txtZonal` y `cboEmpresaColab`. |
| `txtZonal` | Campo Zonal Geográfica | Campo de texto (`txt`) | ReadOnly / Bloqueado | Autocompletado automáticamente en función de la central elegida (ej. `AREQUIPA`, `LIMA CENTRO`). Inmutable. |
| `cboEmpresaColab` | Selector Empresa Colaboradora | Desplegable (`cbo`) | Condicional | Modo Estándar (`/regindPI`): Autocompletado y bloqueado con la EECC natural. Modo Sin Rest. Zona (`/regindPI?zona=true`): Habilitado para libre selección. |

---

## 4. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
Característica: Despliegue de Modal "AGREGAR PLAN OBRA" y Resolución Territorial de Central y EECC

  Criterio 1: Carga reactiva de Proyectos y Subproyectos de Planta Interna
    Dado que un Gestor de Integratel con Permiso DB ID 92 ingresa a "/regindPI"
    Cuando pulsa el botón "AGREGAR PLAN OBRA" (#btnOpenModalAdd)
    Entonces el sistema despliega el modal interactivo "AGREGAR PLAN OBRA" (#modalRegistrarPlanobra)
    Y carga en el selector de PROYECTO (#cboProyecto) únicamente los proyectos activos con tipología Planta Interna
    Y mantiene el selector de SUBPROYECTO (#cboSubproyecto) deshabilitado con el texto "Seleccionar subproyecto"
    Cuando el Gestor selecciona un Proyecto válido
    Entonces el selector de SUBPROYECTO se habilita y muestra exclusivamente los subproyectos asociados a dicho proyecto.

  Criterio 2: Cascada determinística en Modalidad Estándar (Con Restricción de Zona)
    Dado que el Gestor opera en la ruta estándar "/regindPI" con Permiso DB ID 92
    Y tiene desplegado el modal "AGREGAR PLAN OBRA" con Proyecto y Subproyecto seleccionados
    Cuando selecciona la Central "AR1E - 15 DE ENERO" desde el catálogo maestro (#cboCentral)
    Entonces el sistema autocompleta el campo ZONAL (#txtZonal) con "AREQUIPA" en modo solo lectura
    Y autocompleta el campo EMPRESA COLABORADORA (#cboEmpresaColab) con la contrata natural "DOMINION"
    Y bloquea el selector de EMPRESA COLABORADORA impidiendo su modificación manual.

  Criterio 3: Asignación libre de EECC en Modalidad Sin Restricción de Zona
    Dado que un Gestor con Permiso REF-604 ingresa por la ruta especial "/regindPI?zona=true"
    Y tiene desplegado el modal "AGREGAR PLAN OBRA"
    Cuando selecciona la Central "AR1E - 15 DE ENERO"
    Entonces el sistema autocompleta el campo ZONAL con "AREQUIPA" en modo solo lectura
    Pero mantiene el selector de EMPRESA COLABORADORA desbloqueado y habilitado
    Y permite al Gestor desplegar la lista de contratas homologadas ("COMFICA", "DOMINION", "LARI", "TECHTRONIC") y elegir libremente cualquiera de ellas.

  Criterio 4: Denegación de acceso para perfiles no autorizados (EECC)
    Dado que un usuario autenticado con rol de Contratista EECC ("CONTRATISTA_EECC", ID 123) intenta acceder a "/regindPI" o invocar el modal
    Cuando el sistema valida los scopes del token JWT
    Entonces deniega el acceso con código HTTP 403 Forbidden
    Y despliega la alerta de seguridad MSG-SEC-001 impidiendo visualizar el formulario.
```

---

## 5. Consideraciones Técnicas y de Modernización (Docs-as-Code)

### 5.1 Contrato de API Tentativo (REST OpenAPI)

```yaml
openapi: 3.0.3
info:
  title: API de Catálogos y Resolución Territorial para Planta Interna
  version: 1.0.0
paths:
  /api/v1/fija/planta-interna/proyectos-activos:
    get:
      summary: Consulta de proyectos activos clasificados como Planta Interna
      security:
        - BearerAuth: ["fija:pin:gestor", "fija:pin:nacional"]
      responses:
        "200":
          description: Lista de proyectos PIN activos
          content:
            application/json:
              schema:
                type: array
                items:
                  type: object
                  properties:
                    idProyecto: { type: integer, example: 52 }
                    nombreProyecto: { type: string, example: "CABECERAS BANDA ANCHA" }
  /api/v1/fija/proyectos/{idProyecto}/subproyectos-pin:
    get:
      summary: Consulta de subproyectos dependientes de un proyecto PIN
      parameters:
        - name: idProyecto
          in: path
          required: true
          schema: { type: integer }
      responses:
        "200":
          description: Lista de subproyectos dependientes
  /api/v1/fija/centrales/{idCentral}/resolucion-territorial:
    get:
      summary: Cascada determinística de zonal y asignación de EECC por central
      parameters:
        - name: idCentral
          in: path
          required: true
          schema: { type: integer, example: 120 }
        - name: modoSinRestriccion
          in: query
          required: false
          schema: { type: boolean, default: false }
      responses:
        "200":
          description: Datos territoriales resueltos
          content:
            application/json:
              schema:
                type: object
                properties:
                  idCentral: { type: integer }
                  codigoCentral: { type: string, example: "AR1E" }
                  nombreCentral: { type: string, example: "15 DE ENERO" }
                  idZonal: { type: integer, example: 8 }
                  nombreZonal: { type: string, example: "AREQUIPA" }
                  idEmpresaColab: { type: integer, example: 3 }
                  nombreEmpresaColab: { type: string, example: "DOMINION" }
                  permiteSeleccionLibreEECC: { type: boolean, example: false }
```

### 5.2 Modelo de Datos / Entidades Involucradas (Referencial)
* **`proyecto`:** `id_proyecto`, `nombre_proyecto`, `id_tipo_planta` (`2` = Planta Interna).
* **`subproyecto`:** `id_subproyecto`, `id_proyecto`, `nombre_subproyecto`, `cant_factor`.
* **`central` / `nodo`:** `id_central`, `codigo_central`, `nombre_central`, `id_zonal`, `id_empresa_colab`.
* **`empresa_colab`:** `id_empresa_colab`, `nombre_empresa_colab`, `activo`.

### 5.3 Eventos de Integración y Mensajería (Kafka / EDA)
* En caso de operar en Modalidad Sin Restricción de Zona y seleccionar una contrata distinta a la asignada por catálogo, se registra un evento de auditoría en la plataforma.

### 5.4 Auditoría, Logs y Trazabilidad (SSOT)
* Todo acceso al formulario y resolución territorial debe quedar registrado en log de aplicación con identificador de usuario, rol, IP y timestamp (`RN-GLO-002`).\n