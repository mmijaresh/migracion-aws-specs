---
id: "HU-FIJ-255"
title: "Despliegue de Modal y Resolución Territorial de Central y EECC"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
shared_dependencies:
  - "usuarios"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-036"
  - "RN-FIJ-037"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
  cache: "Amazon ElastiCache Redis"
last_updated: "2026-11-11"
---

# HU-FIJ-255 — Despliegue de Modal y Resolución Territorial de Central y EECC

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado con perfil técnico oficial (Permiso DB ID 92 en modalidad estándar o REF-604 en modalidad sin restricción de zona).
* **Quiero:** Acceder a la consola de Registro de Obra PIN, presionar el botón interactivo "AGREGAR PLAN OBRA", desplegar la ventana modal interactiva, seleccionar el Proyecto PIN y su Subproyecto dependiente, y elegir la Central técnica desde el catálogo maestro de 935 sitios, autocompletando de forma determinística la Zonal geográfica en modo solo lectura y gobernando la asignación de Empresa Colaboradora (bloqueada con la contrata natural en modo estándar, o habilitada para libre selección nacional en modo sin restricción de zona).
* **Para:** Asegurar la correcta asignación territorial y contractual de las obras de Planta Interna según las políticas corporativas de Telefónica del Perú, previniendo asignaciones erróneas de contratas en zonas fuera de su cobertura homologada y garantizando la trazabilidad de excepciones territoriales.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-REGINDPI` (Registro Individual de Obra de Planta Interna), Hito 9.1 de Planta Interna.
* **Capacidad Funcional:** Capacidad 1 de 3 del módulo de Registro de Obra PIN (`HU-FIJ-255`), precursora de `HU-FIJ-256` (Parámetros Técnicos y Concatenación de Lugar) y `HU-FIJ-257` (Validación de Cupos y Emisión de Itemplan PIN).
* **Dentro del Alcance:**
  * Renderizado del botón principal "AGREGAR PLAN OBRA" (`#btnOpenModalAdd`) en la cabecera de la vista base `/regindPI`.
  * Apertura interactiva del modal interactivo bloqueante "AGREGAR PLAN OBRA" (`#modalRegistrarPlanobra`).
  * Carga asíncrona de proyectos activos clasificados estrictamente como Planta Interna (`idTipoPlanta = 2`).
  * Carga reactiva de subproyectos dependientes asociados al proyecto seleccionado.
  * Selector con filtrado rápido del catálogo maestro de 935 centrales técnicas (`fija_catalogo_centrales.csv`).
  * Cascada determinística: resolución y autocompletado en modo solo lectura de la Zonal geográfica (`txtZonal`).
  * Gobernanza territorial de Empresa Colaboradora (`cboEmpresaColab`):
    * **Modalidad Estándar (`/regindPI`, Permiso 92):** Autocompletada y bloqueada inmutablemente con la EECC titular de la central.
    * **Modalidad Sin Restricción de Zona (`/regindPI?zona=true`, Permiso REF-604):** Desbloqueada como selector desplegable editable con el catálogo nacional de contratas homologadas activas.
  * Segregación SoD: Denegación de acceso inmediata con HTTP 403 Forbidden y mensaje `MSG-SEC-001` a perfiles contratistas (`CONTRATISTA_EECC`, ID 123).
* **Fuera del Alcance:**
  * Captura de Lugar físico, concatenación automática al Nombre del Plan y subida de archivos adjuntos (cubierto en `HU-FIJ-256`).
  * Validación bloqueante de saldo de cupos anuales de subproyecto y emisión transaccional del código de Itemplan PIN (cubierto en `HU-FIJ-257`).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Toda invocación exige sesión activa con token JWT que contenga el claim de permiso correspondiente: `fija:pin:gestor` (Permiso DB ID 92, 16 perfiles TDP) para ruta estándar, o `fija:pin:nacional` (Permiso Ref REF-604, 9 perfiles TDP) para ruta especial. Intentos de acceso sin token o con rol contratista son denegados con HTTP 401/403. | Seguridad | `MSG-SEC-001` |
| `RN-GLO-002` | Integridad y Auditoría Transaccional | Toda apertura de modal, resolución territorial de central y selección de contrata debe registrar traza de auditoría con identificador de usuario, rol, IP de origen, timestamp y modalidad operativa. | Auditoría | — |
| `RN-FIJ-001` | Tipología Estricta Planta Interna | Los selectores de Proyecto y Subproyecto deben filtrar y cargar exclusivamente aquellos registros cuya tipología de planta corresponda a Planta Interna (`idTipoPlanta = 2`). | Validación de Catálogo | — |
| `RN-FIJ-036` | Cascada Reactiva Determinística Central -> Zonal | La selección de la Central resuelve de forma unívoca y sin intervención del usuario la Zonal técnica correspondiente (`txtZonal`), fijándola en modo solo lectura (`ReadOnly`). | Integridad Territorial | `MSG-FIJ-9203` |
| `RN-FIJ-037` | Gobernanza Territorial de EECC | En Modalidad Estándar (`/regindPI`), el selector de EECC se bloquea con la contrata titular de la central. En Modalidad Sin Restricción (`/regindPI?zona=true`), el selector se desbloquea para libre asignación nacional (excluyendo mandatoriamente la EECC ID 11 `NO ASIGNADA`). En caso de adjudicación por bypass territorial, se registra estampa de excepción en bitácora. | Gobernanza de Asignación | `MSG-FIJ-037` |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos (OAuth2 / ABAC):**
  * Modalidad Estándar: Permiso DB ID `92` ("Registro Obra PIN"), Claim JWT `scope: fija:pin:gestor` (16 perfiles TDP autorizados).
  * Modalidad Sin Restricción: Permiso Ref `REF-604` ("Registro Obra PIN (Sin Rest. Zona)"), Claim JWT `scope: fija:pin:nacional` (9 perfiles TDP autorizados: jefaturas y soporte central).
  * Perfiles EECC (`CONTRATISTA_EECC`, ID `123`): Denegación estricta con HTTP 403 Forbidden.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/fija/planta-interna/proyectos-activos`: Consulta proyectos activos clasificados como Planta Interna (`idTipoPlanta = 2`).
  * `GET /api/v1/fija/proyectos/{idProyecto}/subproyectos-pin`: Consulta subproyectos dependientes del proyecto seleccionado.
  * `GET /api/v1/fija/centrales`: Retorna el catálogo maestro de 935 sitios con soporte de búsqueda por texto o código.
  * `GET /api/v1/fija/centrales/{idCentral}/resolucion-territorial`: Resuelve Zonal y EECC natural según `fija_catalogo_centrales.csv`, evaluando el parámetro `modoSinRestriccion`.
  * `GET /api/v1/fija/empresas-colaboradoras`: Retorna catálogo nacional de EECC homologadas para selección manual libre en modalidad especial.
* **Modelo Relacional (PostgreSQL Aurora Serverless v2):**
  * Tablas involucradas: `fija_catalogo.proyecto`, `fija_catalogo.subproyecto`, `fija_catalogo.central`, `fija_catalogo.zonal`, `fija_catalogo.empresa_colab`, `fija_operativa.log_resolucion_territorial_pi`.
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.fija.planta-interna.auditoria.v1`.
  * Evento: `pe.telefonica.fija.pin.excepcion_territorial_registrada` (emitido al seleccionar contrata fuera de zona en modo `REF-604`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-255 @smoke @happy_path
Escenario: Apertura de modal y carga reactiva de proyectos y subproyectos PIN
  Dado que el Gestor de Integratel con permiso "fija:pin:gestor" ingresa a la consola "/regindPI"
  Cuando pulsa el botón "AGREGAR PLAN OBRA" (#btnOpenModalAdd)
  Entonces el sistema despliega el modal interactivo "AGREGAR PLAN OBRA" (#modalRegistrarPlanobra)
  Y el selector de PROYECTO (#cboProyecto) presenta únicamente proyectos activos con tipología Planta Interna (idTipoPlanta = 2)
  Y el selector de SUBPROYECTO (#cboSubproyecto) permanece deshabilitado mostrando "Seleccionar subproyecto"
  Cuando el Gestor selecciona un Proyecto válido
  Entonces el selector de SUBPROYECTO se habilita y lista exclusivamente los subproyectos dependientes de dicho proyecto.

@HU-FIJ-255 @validation @business_rule
Escenario: Cascada determinística de Central a Zonal y EECC en Modalidad Estándar
  Dado que el Gestor opera en la ruta estándar "/regindPI" con Permiso DB ID 92
  Y tiene desplegado el modal "AGREGAR PLAN OBRA" con Proyecto y Subproyecto seleccionados
  Cuando selecciona la Central "AR1E - 15 DE ENERO" (#cboCentral)
  Entonces el sistema autocompleta el campo ZONAL (#txtZonal) con "AREQUIPA" en modo solo lectura
  Y autocompleta el campo EMPRESA COLABORADORA (#cboEmpresaColab) con la contrata natural "DOMINION"
  Y bloquea el selector de EMPRESA COLABORADORA impidiendo cualquier alteración manual.

@HU-FIJ-255 @exception @unrestricted_zone
Escenario: Selección libre de EECC a nivel nacional en Modalidad Sin Restricción de Zona
  Dado que un Gestor con Permiso REF-604 ingresa por la ruta especial "/regindPI?zona=true"
  Y tiene desplegado el modal "AGREGAR PLAN OBRA"
  Cuando selecciona la Central "AR1E - 15 DE ENERO"
  Entonces el sistema autocompleta el campo ZONAL con "AREQUIPA" en modo solo lectura
  Pero mantiene el selector de EMPRESA COLABORADORA (#cboEmpresaColab) desbloqueado y editable
  Y permite al Gestor elegir libremente entre las contratas homologadas ("COMFICA", "DOMINION", "LARI", "TECHTRONIC")
  Y excluye de forma mandatoria la opción ID 11 "NO ASIGNADA".

@HU-FIJ-255 @security @sod
Escenario: Denegación de acceso para contratistas externos (Segregación SoD)
  Dado que un usuario autenticado con rol "CONTRATISTA_EECC" (ID 123) intenta acceder a "/regindPI"
  Cuando el sistema evalúa los claims del token JWT
  Entonces deniega la solicitud con código de respuesta HTTP 403 Forbidden
  Y despliega la alerta de seguridad MSG-SEC-001 impidiendo la apertura del formulario.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento y NFR SLA:**
  * Despliegue de modal y carga inicial de proyectos $< 300\text{ ms}$ en $p95$.
  * Resolución determinística de Zonal y EECC al cambiar Central $< 150\text{ ms}$ haciendo uso de caché Redis en servidor.
  * Soporte de concurrencia de al menos 150 gestores simultáneos de Planta Interna.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración $\ge 85\%$ en frontend Angular y backend Spring Boot.
* **DoR Checklist (Definition of Ready):**
  * Reglas oficiales `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-036`, `RN-FIJ-037` catalogadas y verificadas en SSOT.
  * Catálogo maestro de 935 centrales consolidado en `fija_catalogo_centrales.csv`.
  * Matriz de 16 perfiles estándar (Permiso 92) y 9 perfiles especiales (REF-604) alineada con `usuarios.md`.
* **DoD Checklist (Definition of Done):**
  * Pruebas automatizadas BDD Gherkin ejecutadas y en estado verde.
  * Análisis de código estático SonarQube sin vulnerabilidades (Quality Gate Passed).
  * Control de acceso y claim JWT verificado para ambos permisos (92 y REF-604) y rechazo 403 para contratistas.
  * Entregables Docs-as-Code generados y visores HTML operativos.
