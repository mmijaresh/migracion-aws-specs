---
id: "HU-FIJ-255"
title: "Especificación Funcional: Despliegue de Modal y Resolución Territorial de Central y EECC"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-REGINDPI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/registro_individual_planta_interna.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-036"
  - "RN-FIJ-037"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-11-11"
---

# Especificación Funcional: HU-FIJ-255 — Despliegue de Modal y Resolución Territorial de Central y EECC

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado con perfiles técnicos oficiales habilitados en la plataforma (16 perfiles autorizados con Permiso DB ID 92 para modalidad estándar o 9 perfiles autorizados con Permiso Ref REF-604 para modalidad sin restricción de zona).
* **Quiero:** Acceder a la consola de Registro de Obra PIN, pulsar el botón de acción principal "AGREGAR PLAN OBRA", desplegar la ventana modal interactiva bloqueante, seleccionar el Proyecto PIN y su Subproyecto dependiente, y elegir la Central técnica desde el catálogo maestro de 935 sitios, de modo que el sistema autcomplete automáticamente la Zonal geográfica (en modo solo lectura) y gestione la asignación de Empresa Colaboradora según la modalidad operativa del usuario: bloqueada con la contrata titular en modo estándar, o desbloqueada para libre selección nacional en modo sin restricción de zona.
* **Para:** Asegurar la correcta asignación territorial y contractual de las obras de Planta Interna según las políticas corporativas de Telefónica del Perú, evitando asignaciones erróneas de contratas en zonas fuera de su cobertura homologada, garantizando la segregación de funciones frente a contratistas externos y registrando la debida trazabilidad en caso de excepciones territoriales autorizadas.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

El aprovisionamiento de infraestructura de telecomunicaciones en Planta Interna (salas técnicas de conmutación, transmisión, cabeceras de fibra óptica y acondicionamiento de potencia) requiere un estricto control de gobernanza territorial. Cada central telefónica o nodo de distribución (MDF) se encuentra asignado a una zonal geográfica específica y a una Empresa Colaboradora (EECC) titular homologada (por ejemplo, Dominion, Comfica, Lari o Techtronic).

En la arquitectura operativa de Telefónica del Perú, la creación de obras PIN no debe ser ejecutada por las empresas contratistas, sino exclusivamente por el equipo gestor interno de Integratel (TDP). Adicionalmente, el sistema debe contemplar dos modalidades de operación:

1. **Modalidad Estándar (`/regindPI` con Permiso DB ID 92):** Diseñada para la operación habitual de los gestores zonales y de redes. Al seleccionar la central técnica, el sistema resuelve la zonal y bloquea la Empresa Colaboradora asignando de forma inmutable la contrata natural adjudicada a dicha central.
2. **Modalidad Sin Restricción de Zona (`/regindPI?zona=true` con Permiso Ref REF-604):** Diseñada exclusivamente para jefaturas y soporte central. Otorga una atribución especial de bypass territorial que desbloquea el selector de contrata, permitiendo adjudicar la obra a cualquier EECC homologada a nivel nacional (por ejemplo, para atender contingencias, redistribución de carga de trabajo o proyectos troncales especializados).

Esta historia de usuario aborda la Capacidad 1 del módulo: el disparador operativo de apertura de la ventana modal y la cascada determinística de selección de proyecto, subproyecto, central, zonal y gobernanza de contrata.

### 2.1 Wireframe Conceptual (Disposición Visual de Controles)

```text
+----------------------------------------------------------------------------------------------------------+
| CONSOLA DE GESTION: REGISTRO DE OBRA PLANTA INTERNA                                    [TDP Gestor] [X] |
+----------------------------------------------------------------------------------------------------------+
| Barra de Acciones Principales:                                                                           |
| [  AGREGAR PLAN OBRA  ] (#btnOpenModalAdd)                                                               |
+----------------------------------------------------------------------------------------------------------+
|                                                                                                          |
| [VENTANA MODAL: AGREGAR PLAN OBRA] (#mdlRegistrarPlanobra)                                               |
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
| | (Continuación de campos operativos en HU-FIJ-256: Lugar, Fechas, Itemplan PE, Carga de Archivo...)   | |
| +------------------------------------------------------------------------------------------------------+ |
+----------------------------------------------------------------------------------------------------------+
```

### 2.2 Matriz de Componentes de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `btnOpenModalAdd` | Botón de Acción Principal | Sí | Disparador de apertura del formulario. Evento `onClick`. | Ubicado en la vista base de la consola. Al pulsarlo, inicializa los estados reactivos y abre el modal `#mdlRegistrarPlanobra`. |
| `mdlRegistrarPlanobra` | Ventana Modal Bloqueante | Sí | Contenedor interactivo del formulario de alta. | Modal centrado con fondo atenuado (`backdrop: static`) que impide interacción con la pantalla de fondo durante el registro. |
| `cboProyecto` | Selector Desplegable | Sí | Selector de Proyecto PIN. Evento `onSelectionChange`. | Carga asíncrona de proyectos activos con tipología Planta Interna (`idTipoPlanta = 2`). Al seleccionar, limpia y repuebla `cboSubproyecto`. |
| `cboSubproyecto` | Selector Desplegable | Sí | Selector de Subproyecto dependiente. Evento `onSelectionChange`. | Deshabilitado por defecto hasta que se elija un Proyecto. Muestra exclusivamente subproyectos asociados al proyecto activo. |
| `cboCentral` | Selector con Búsqueda Rápida | Sí | Selector de Central telefónica / MDF. Evento `onSelectionChange`. | Catálogo maestro de 935 sitios (`fija_catalogo_centrales.csv`). Al seleccionar central, detona la cascada determinística de Zonal y EECC. |
| `txtZonal` | Cuadro de Texto | Sí | Visualizador de la Zonal geográfica resuelta. | **Bloqueado (solo lectura / ReadOnly).** Resuelto automáticamente según la central elegida (ej: AREQUIPA, LIMA SUR, TRUJILLO). |
| `cboEmpresaColab` | Selector Condicional | Sí | Selector / Visualizador de Empresa Colaboradora. | **Comportamiento Dual según Perfil y Ruta:** (1) En `/regindPI` (Permiso 92): Autocompletado y bloqueado inmutablemente con la EECC natural. (2) En `/regindPI?zona=true` (Permiso REF-604): Habilitado y editable para libre asignación nacional. Excluye EECC ID 11. |
| `btnCloseModal` | Botón Secundario | No | Cancelación de registro. Evento `onClick`. | Cierra la ventana modal, resetea todos los campos del formulario reactivo y no persiste datos. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso Centralizado y Segregación SoD):** Toda interacción con la consola de Registro de Obra PIN exige una sesión activa con token JWT válido que posea los claims correspondientes:
  * **Modalidad Estándar:** Claim `fija:pin:gestor` asociado al Permiso DB ID `92` ("Registro Obra PIN"), disponible para 16 perfiles técnicos TDP.
  * **Modalidad Sin Restricción de Zona:** Claim `fija:pin:nacional` asociado al Permiso Ref `REF-604` ("Registro Obra PIN (Sin Rest. Zona)"), reservado para 9 perfiles TDP de jefaturas y soporte central.
  * **Segregación de Funciones (SoD):** Todo intento de acceso por perfiles de contratistas externos (`CONTRATISTA_EECC`, ID `123`) es revocado inmediatamente con respuesta HTTP 403 Forbidden y la alerta `MSG-SEC-001`.
* **`RN-GLO-002` (Auditoría y Trazabilidad Transaccional):** Toda apertura de modal, resolución de central y selección de contrata queda registrada en bitácora con identificador único de usuario, rol, IP de origen, timestamp y modalidad operativa.
* **`RN-FIJ-001` (Tipología Exclusiva de Planta Interna):** Los proyectos y subproyectos listados en el formulario deben pertenecer estrictamente a la clasificación de Planta Interna (`idTipoPlanta = 2`). Queda prohibida la carga de proyectos de Planta Externa u Obras Públicas en este módulo.
* **`RN-FIJ-036` (Cascada Reactiva Determinística Central -> Zonal y Jefatura):** Al seleccionar la Central (MDF) desde el catálogo maestro, el sistema resuelve automáticamente y sin intervención del usuario:
  1. `Zonal`: Campo autocompletado en modo solo lectura (`txtZonal`) con la zonal técnica inmutable de la central.
  2. `Jefatura`: Clasificación territorial interna (Lima / Provincia) utilizada internamente para el costeo de mano de obra.
* **`RN-FIJ-037` (Gobernanza Territorial de EECC y Flexibilidad por Zona):**
  * **Modalidad Estándar (`/regindPI`):** El campo `cboEmpresaColab` se autocompleta con la contrata natural titular de la central según `fija_catalogo_centrales.csv` y se bloquea inmutablemente (`disabled = true`).
  * **Modalidad Sin Restricción de Zona (`/regindPI?zona=true`):** El campo `cboEmpresaColab` se desbloquea como lista desplegable editable, preseleccionando la contrata natural pero permitiendo al gestor seleccionar cualquier EECC homologada activa a nivel nacional.
  * **Exclusión Mandatoria de EECC ID 11:** En todas las modalidades operativas, la opción ID 11 (`NO ASIGNADA` / `RESTRINGIDA`) queda deshabilitada y excluida para asignación de obras.
  * **Auditoría de Bypass Territorial:** Cuando se utiliza la modalidad sin restricción y se asigna una contrata distinta a la natural, se estampa en auditoría el flag de excepción zonal.

### 3.2 Matriz de Mensajes Oficiales del Sistema

| Código Formal SSOT | Tipo de Notificación UI | HTTP Status | Regla Vinculada | Mensaje Literal Oficial en Pantalla |
|---|:---:|:---:|:---:|---|
| `MSG-SEC-001` | Alerta Modal de Seguridad | `403 Forbidden` | `RN-GLO-001` | "Acceso denegado: Su perfil no cuenta con permisos para registrar obras de Planta Interna." |
| `MSG-FIJ-9203` | Notificación Reactiva | `422 Unprocessable` | `RN-FIJ-036` | "Seleccionar subproyecto" |
| `MSG-FIJ-037` | Notificación Informativa | `200 OK` | `RN-FIJ-037` | "Modalidad sin restricción de zona activa: Selección libre de contratista a nivel nacional habilitada." |

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

### 4.1 Diagrama de Navegación y Resolución Territorial de Contrata

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Gestor TDP accede a la consola de Planta Interna"]) --> EvaluarRuta{"¿Variante de Ruta y Permiso?"}
    
    EvaluarRuta -- "Ruta /regindPI (Permiso 92)" --> ModoEstandar["🔒 Modalidad Estándar: Gobernanza zonal con EECC bloqueada"]
    EvaluarRuta -- "Ruta /regindPI?zona=true (REF-604)" --> ModoSinZona["🔓 Modalidad Sin Restricción: Bypass territorial con EECC editable"]
    EvaluarRuta -- "Perfil Contratista EECC" --> BloqueoSoD["🔴 MSG-SEC-001: Acceso Denegado (HTTP 403)"]
    BloqueoSoD --> FinDenegado(["🔴 Fin: Acceso Revocado"])
    
    ModoEstandar --> BtnModal["🖱️ Clic en 'AGREGAR PLAN OBRA' (#btnOpenModalAdd)"]
    ModoSinZona --> BtnModal
    
    BtnModal --> OpenModal["📋 Desplegar Modal Interactivo 'AGREGAR PLAN OBRA' (#mdlRegistrarPlanobra)"]
    OpenModal --> CargaProyectos["⚙️ Cargar asíncronamente proyectos activos PIN (idTipoPlanta = 2)"]
    
    CargaProyectos --> SelectProy["1. Gestor selecciona PROYECTO PIN (#cboProyecto)"]
    SelectProy --> CargaSubproy["⚙️ Cargar reactivamente subproyectos dependientes"]
    CargaSubproy --> SelectSubproy["2. Gestor selecciona SUBPROYECTO PIN (#cboSubproyecto)"]
    
    SelectSubproy --> SelectCentral["3. Gestor selecciona CENTRAL / MDF (Catálogo de 935 sitios) (#cboCentral)"]
    SelectCentral --> CascadaTerritorial["⚙️ Cascada Determinística RN-FIJ-036: Autocompletar ZONAL en modo ReadOnly (#txtZonal)"]
    
    CascadaTerritorial --> VerificaModoEECC{"¿Modalidad Operativa Activa?"}
    
    VerificaModoEECC -- "Modalidad Estándar" --> AsignaEECCBloqueada["🔒 Asignar EECC titular de la central y bloquear selector (#cboEmpresaColab)"]
    VerificaModoEECC -- "Modalidad Sin Restricción" --> HabilitaEECCLibre["🔓 Preseleccionar EECC natural sugerida, habilitar selector libre nacional (#cboEmpresaColab) y excluir EECC ID 11"]
    
    HabilitaEECCLibre --> GestorEligeEECC["Gestor selecciona libremente la EECC deseada"]
    
    AsignaEECCBloqueada --> ReadyPaso2["✅ Resolución Territorial Completada Conforme"]
    GestorEligeEECC --> ReadyPaso2
    
    ReadyPaso2 --> FinPaso1(["🟢 Fin HU-FIJ-255: Continuar con Datos Operativos en HU-FIJ-256"])
```

---

## 5. Prototipos de Pantalla y Comportamiento To-Be

### 5.1 Vista Base de la Consola (`/regindPI`)
Al autenticarse en la plataforma, el Gestor de Integratel visualiza la consola de gestión de Planta Interna que presenta:
1. **Barra de Herramientas Superior:**
   * Título institucional del módulo: "Mantenimiento / Registro de Obras Planta Interna".
   * Indicador del usuario activo con su rol técnico asignado (ej: `TERRITORIO_INGENIERIA_PIN_GESTOR`).
   * Botón destacado de acción principal **"AGREGAR PLAN OBRA"** (`#btnOpenModalAdd`), con estilo prominente que resalta visualmente en la cabecera.
2. **Grilla de Obras:**
   * Tabla con el histórico de obras de Planta Interna registradas previamente para trazabilidad operativa.

### 5.2 Ventana Modal Bloqueante "AGREGAR PLAN OBRA" (`#mdlRegistrarPlanobra`)
Al presionar el botón "AGREGAR PLAN OBRA", la interfaz atenúa el fondo y muestra la ventana modal interactiva:
1. **Encabezado del Modal:**
   * Denominación clara: "AGREGAR PLAN OBRA".
   * Botón de cierre rápido (`[X]`) en la esquina superior derecha.
2. **Sección de Clasificación y Proyecto (Selectores en Cascada):**
   * **Campo PROYECTO (`#cboProyecto`):** Menú desplegable que muestra la lista de proyectos de Planta Interna activos. Placeholder inicial: *"Seleccionar Proyecto PIN"*.
   * **Campo SUBPROYECTO (`#cboSubproyecto`):** Deshabilitado inicialmente mostrando *"Seleccionar subproyecto"*. Al seleccionar un proyecto, se activa y despliega exclusivamente los subproyectos pertenecientes a dicho proyecto.
3. **Sección Territorial y Asignación de Contrata:**
   * **Campo CENTRAL / MDF (`#cboCentral`):** Selector desplegable con caja de búsqueda predictiva integrada que permite buscar por código de central (ej: `AR1E`) o nombre del sitio (ej: `15 DE ENERO`) sobre el universo de 935 sitios técnicos.
   * **Campo ZONAL (`#txtZonal`):** Campo de texto estilizado en modo solo lectura (`ReadOnly`), con fondo gris claro y cursor bloqueado, que refleja instantáneamente la zonal asociada (ej: `AREQUIPA`, `LIMA CENTRO`).
   * **Campo EMPRESA COLABORADORA (`#cboEmpresaColab`):**
     * **En Modalidad Estándar (`/regindPI`):** Muestra el nombre de la contratista natural (ej: `DOMINION`) con selector deshabilitado (`disabled = true`) y un icono de candado indicando gobernanza zonal activa.
     * **En Modalidad Sin Restricción (`/regindPI?zona=true`):** Muestra la lista desplegable interactiva y editable con las contratas homologadas nacionales (`COMFICA`, `DOMINION`, `LARI`, `TECHTRONIC`), con la contrata natural seleccionada por defecto pero permitiendo el cambio manual inmediato. La opción `NO ASIGNADA` (ID 11) se muestra deshabilitada de forma obligatoria.

---

## 6. Escenarios Operativos de Usuario

### Escenario 1: Apertura y Resolución Territorial en Modalidad Estándar (Permiso 92)
1. El Gestor de Planta Interna (`TERRITORIO_INGENIERIA_PIN_GESTOR`, ID 144) ingresa a la ruta base `/regindPI`.
2. Presiona el botón "AGREGAR PLAN OBRA" (`#btnOpenModalAdd`).
3. El sistema despliega la ventana modal `#mdlRegistrarPlanobra` y carga los proyectos PIN activos.
4. El gestor selecciona el proyecto "CABECERAS BANDA ANCHA".
5. El sistema habilita el selector de Subproyecto y presenta las opciones dependientes (ej: "ADECUACION DE SALA", "AMPLIACION DE RACK").
6. El gestor selecciona el subproyecto "ADECUACION DE SALA".
7. En el selector de Central, escribe "15 DE ENERO" y selecciona "AR1E - 15 DE ENERO".
8. Inmediatamente y de forma reactiva:
   * El campo Zonal se completa con "AREQUIPA" en modo solo lectura.
   * El selector de Empresa Colaboradora se autocompleta con "DOMINION" y se bloquea inmutablemente.
9. El gestor queda habilitado para ingresar los datos operativos de Lugar y Fechas (Capacidad 2, `HU-FIJ-256`).

### Escenario 2: Asignación Libre de Contrata en Modalidad Sin Restricción de Zona (Permiso REF-604)
1. La Jefatura de Despliegue Red Fija (`DESPLIEGUE_REDES_JEFE`, ID 119) ingresa a la ruta especial `/regindPI?zona=true`.
2. El sistema valida el claim JWT `fija:pin:nacional` y habilita el entorno de excepción territorial.
3. Presiona el botón "AGREGAR PLAN OBRA" y selecciona el Proyecto y Subproyecto correspondiente.
4. Selecciona la Central "AR1E - 15 DE ENERO".
5. El sistema autocompleta el campo Zonal con "AREQUIPA" (solo lectura).
6. El selector de Empresa Colaboradora se presenta desbloqueado y editable, mostrando inicialmente "DOMINION" como sugerencia.
7. Debido a una redistribución de capacidad operativa autorizada, la Jefatura cambia la contrata seleccionando "LARI".
8. El sistema acepta la selección libre de contrata y prepara el flag de excepción zonal para la bitácora de auditoría.

### Escenario 3: Bloqueo de Acceso para Perfil Contratista Externo (SoD)
1. Un usuario autenticado con perfil de contratista (`CONTRATISTA_EECC`, ID 123) intenta navegar hacia la URL `/regindPI` o invocar el endpoint de catálogo.
2. El API Gateway y el Resource Server de Spring Boot interceptan la petición y evalúan los scopes del token JWT.
3. Al detectar la carencia de los claims requeridos (`fija:pin:gestor` o `fija:pin:nacional`), el sistema revoca la solicitud emitiendo respuesta HTTP 403 Forbidden.
4. La interfaz despliega la alerta de seguridad modal `MSG-SEC-001`: *"Acceso denegado: Su perfil no cuenta con permisos para registrar obras de Planta Interna."*
5. No se muestra la consola ni se permite acceder al formulario de alta.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-255 @smoke @happy_path
Escenario: Despliegue de modal y carga reactiva en cascada de Proyecto y Subproyecto PIN
  Dado que el Gestor de Integratel con permiso "fija:pin:gestor" accede a "/regindPI"
  Cuando presiona el botón "AGREGAR PLAN OBRA" (#btnOpenModalAdd)
  Entonces el sistema despliega el modal interactivo "AGREGAR PLAN OBRA" (#mdlRegistrarPlanobra)
  Y el selector de PROYECTO (#cboProyecto) lista exclusivamente proyectos activos de Planta Interna (idTipoPlanta = 2)
  Y el selector de SUBPROYECTO (#cboSubproyecto) se inicializa deshabilitado con el texto "Seleccionar subproyecto"
  Cuando el Gestor selecciona un Proyecto válido de la lista
  Entonces el selector de SUBPROYECTO se habilita inmediatamente
  Y muestra únicamente los subproyectos dependientes asociados a dicho proyecto.

@HU-FIJ-255 @validation @deterministic_cascade
Escenario: Cascada determinística de Central a Zonal y EECC bloqueada en Modalidad Estándar
  Dado que el Gestor opera en la ruta estándar "/regindPI" con Permiso DB ID 92
  Y tiene abierto el modal "AGREGAR PLAN OBRA" con Proyecto y Subproyecto seleccionados
  Cuando selecciona la Central "AR1E - 15 DE ENERO" desde el catálogo maestro (#cboCentral)
  Entonces el sistema autocompleta el campo ZONAL (#txtZonal) con el valor "AREQUIPA" en modo solo lectura
  Y autocompleta el campo EMPRESA COLABORADORA (#cboEmpresaColab) con la contrata "DOMINION"
  Y bloquea el selector de EMPRESA COLABORADORA con el atributo disabled
  Y no permite al Gestor modificar manualmente la contratista.

@HU-FIJ-255 @exception @unrestricted_zone
Escenario: Asignación libre y desbloqueada de EECC en Modalidad Sin Restricción de Zona
  Dado que un Gestor con Permiso REF-604 accede mediante la ruta "/regindPI?zona=true"
  Y tiene desplegado el modal "AGREGAR PLAN OBRA"
  Cuando selecciona la Central "AR1E - 15 DE ENERO"
  Entonces el sistema autocompleta el campo ZONAL con "AREQUIPA" en modo solo lectura
  Pero mantiene el selector de EMPRESA COLABORADORA desbloqueado, activo y editable
  Y permite al Gestor desplegar la lista de contratas homologadas ("COMFICA", "DOMINION", "LARI", "TECHTRONIC")
  Y seleccionar libremente una contrata distinta a la asignada territorialmente
  Y mantiene deshabilitada de forma mandatoria la opción ID 11 "NO ASIGNADA".

@HU-FIJ-255 @security @sod
Escenario: Denegación de acceso para contratistas externos
  Dado que un usuario autenticado posee el rol "CONTRATISTA_EECC" (ID 123)
  Cuando intenta acceder a la ruta "/regindPI" o invocar el modal de alta
  Entonces el sistema revoca la petición con código de respuesta HTTP 403 Forbidden
  Y despliega la alerta de seguridad modal MSG-SEC-001: "Acceso denegado: Su perfil no cuenta con permisos para registrar obras de Planta Interna."
  Y no muestra ningún control ni catálogo del formulario.
```

---

## 8. Evidencias Visuales y Referencias As-Is

### 8.1 Evidencias Visuales del Sistema
* **Vista Base de la Consola:**  
  ![Consola de Registro Obra PIN](assets/Registro Plan Obra - Planta Interna - Vista inicial.png)  
  *Ilustración 1: Vista inicial de la consola `/regindPI` donde se aprecia la barra superior con el botón principal "AGREGAR PLAN OBRA" y la grilla de consulta.*

* **Modal de Registro de Plan Obra:**  
  ![Modal Agregar Plan Obra](assets/Modal - Registrar plan obra.png)  
  *Ilustración 2: Ventana modal bloqueante que despliega los selectores de Proyecto, Subproyecto, Central y la asignación territorial de Zonal y Empresa Colaboradora.*

### 8.2 Trazabilidad de Código Legacy As-Is
* **Rutas Web Originales:** `/regindPI` (Permiso DB 92) y `/regindPI?zona=true` (Permiso REF-604).
* **Controlador Backend Legacy:** `cf_plan_obra/C_planobra_pi.php` (métodos `getEECCPI`, `getZonalPI`).
* **Vista Legacy:** `vf_plan_obra/v_registro_individual_pi.php`.
* **Diagnóstico de Deuda Técnica As-Is:**
  * En la arquitectura legacy, la resolución de centrales y zonal realizaba peticiones síncronas bloqueantes en JavaScript Vanilla sin gestión de estado ni manejo de reintentos.
  * La conmutación entre modo con zona y sin zona se evaluaba exclusivamente mediante un parámetro de URL fácilmente manipulable en cliente (`?zona=true`), sin validación robusta de tokens en el servidor.
* **Modernización Cloud Target To-Be:**
  * Frontend Angular 18+ reactivo con formularios reactivos (`ReactiveFormsModule`) y Signals para reactividad declarativa sin memory leaks.
  * Backend Spring Boot 3 con Spring Security OAuth2 Resource Server que valida criptográficamente los claims JWT en el servidor independientemente de los parámetros de consulta en el cliente.
  * Catálogo maestro de 935 sitios indexado en caché Redis (Amazon ElastiCache) para respuestas sub-milisegundo.

---

## 9. Matriz de Dependencias e Impacto

* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-REGINDPI` ([registro_individual_planta_interna.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/registro_individual_planta_interna.md)), Hito 9.1 de Planta Interna en [planta_interna.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/planta_interna.md).
* **Historias Precursoras:** Ninguna (esta historia constituye el punto de entrada y apertura del formulario de alta individual).
* **Historias Sucesivas Inmediatas:**
  * `HU-FIJ-256` (Capacidad 2): Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos.
  * `HU-FIJ-257` (Capacidad 3): Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal.
* **Dependencias Transversales de Bounded Context:**
  * Bounded Context `usuarios`: Validación de roles RBAC y claims JWT para perfiles TDP autorizados.
  * Catálogo Geográfico: Catálogo maestro unificado de 935 sitios técnicos (`fija_catalogo_centrales.csv`).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional (Definition of Ready):**
  - [x] Controles de interfaz normalizados con nomenclatura estándar Java/.NET (`btn`, `mdl`, `cbo`, `txt`).
  - [x] Reglas oficiales `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-036`, `RN-FIJ-037` incorporadas.
  - [x] Diagrama Mermaid nativo validado con sintaxis blindada (estadios `id(["..."])`, labels entre comillas y CERO tags HTML).
  - [x] Criterios de aceptación BDD estructurados en escenarios Gherkin exhaustivos.
  - [x] Evidencias visuales As-Is copiadas a la carpeta local `assets/` y referenciadas en Markdown puro.

* **DoD Funcional (Definition of Done):**
  - [ ] Apertura del modal interactivo `#mdlRegistrarPlanobra` validada en Angular 18+ sin parpadeos ni deformaciones visuales.
  - [ ] Cascada reactiva Proyecto -> Subproyecto verificada con filtrado estricto de Planta Interna (`idTipoPlanta = 2`).
  - [ ] Selector de Central verificado contra el catálogo maestro de 935 sitios técnicos con búsqueda predictiva.
  - [ ] Comportamiento dual verificado: `cboEmpresaColab` bloqueado en `/regindPI` vs desbloqueado en `/regindPI?zona=true`.
  - [ ] Denegación de acceso 403 y despliegue de `MSG-SEC-001` verificados para perfiles de contratas externas.
