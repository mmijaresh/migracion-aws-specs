---
flow_id: "FL-FIJ-RT-OBT-FORM-DISENO"
name: "Sub-Flujo Estación Diseño Oficial de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "IN_REVIEW"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra.md"
child_flows: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-004"
  - "RN-FIJ-011"
participants:
  - "Proyectista de Red Perfil EECC DISENO [19]"
  - "Supervisor de Diseño Perfil DISENO [9]"
  - "Gestor de Obra TDP Perfil GESTOR VIP [10]"
  - "HubLean Core / Sistema PlanObra"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-023"
  antecessor_stories:
    - "HU-FIJ-022"
  successor_stories:
    - "HU-FIJ-024"
legacy_trace:
  route: "/obtFormularioDiseno"
  permission_db_id: 204
  permission_parent_id: 246
  module_id: 2
  controller: "cf_pqt_obra_diseno/C_pqt_diseno.php"
  rag_collection: "code_docs_fija"
---

# Sub-Flujo Estación Diseño Oficial de Obra (`/obtFormularioDiseno`)

> **Identificador Único:** `FL-FIJ-RT-OBT-FORM-DISENO`  
> **Propósito Operativo:** Formalización del expediente técnico de ingeniería, captura y validación de metrados de red, carga de planos de trazado (DWG/PDF/ZIP), emisión de Órdenes de Trabajo de Diseño y aprobación oficial para habilitar la transición hacia licencias municipales o inicio de obra en el ciclo de vida de Red Fija.  
> **Ruta Principal:** `/obtFormularioDiseno` (Permiso DB: `204`, Menú Padre ID: `246`)  
> **Dominio de Negocio:** `fija` | **Subdominio:** `despliegue_fija`  
> **Flujo Orquestador Padre:** [`pqt_gestionar_obra.md`](../pqt_gestionar_obra.md)  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el procedimiento técnico y operativo de formulación, revisión y validación de expedientes de ingeniería en la **Estación 2: Diseño** del ciclo de vida de obras de Red Fija. El subflujo gobierna la captura de metrados de canalización y tendido aéreo/subterráneo, la cuantificación de postes y cámaras de registro, la asignación de licencias con entidades municipales o ministeriales (MTC, MML, SEIA, INC), la emisión de la Orden de Trabajo de Diseño (PO de Mano de Obra de Diseño) y la aprobación técnica formal requerida para avanzar a la fase de licencias o ejecución física de obra.

En proyectos de **Planta Interna (PIN)**, el diseño oficial contempla los diagramas de conexionado óptico, escalerillas, distribución de energía DC/AC y bastidores de parcheo (ODF). En iniciativas de **Planta Externa (PEX)**, certifica la topología de cableado troncal, cajas terminales ópticas (CTO) y cámaras de empalme.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Proyectista EECC Perfil EECC DISENO [19] | Supervisor Diseño Perfil DISENO [9] | Gestor Obra TDP Perfil GESTOR VIP [10] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Formulario y Validación RBAC** | **R** | **A** | **C** | **S** (Valida Permiso DB 204) |
| **2. Captura de Metrados de Red y Planos CAD/PDF** | **R** | **C** | I | **S** (Valida formatos DWG/PDF/ZIP) |
| **3. Declaración de Licencias y Entidades** | **R** | **A** | **C** | **S** (Registra entidades y matrices) |
| **4. Generación y Emisión de PO de Diseño** | **C** | **R** | **A** | **S** (Aplica baremos contractuales) |
| **5. Aprobación Oficial y Transición de Ciclo de Vida** | I | **R** | **A** | **S** (Actualiza estado a Licencias u Obra) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Seguridad
1. **Autenticación Válida (`RN-GLO-002`):** Sesión corporativa activa en la plataforma PlanObra / HubLean.
2. **Autorización RBAC (`RN-GLO-001`):** Asignación mandatoria del Permiso DB 204: "Form. Diseño" (Módulo Paquetizado de Red Fija, Menú Padre ID: 246). Perfiles autorizados: Administrador Perfil ADMINISTRADOR [4], Proyectista de Red Perfil DISENO [9], Gestor VIP Perfil GESTOR VIP [10], Analista de Operaciones Perfil TELEFONICA DUO [16], Empresa Colaboradora de Diseño Perfil EECC DISENO [19], Gestor CAP Perfil CAP [45], Empresa Colaboradora Integral Perfil EECC INTEGRAL [58], Diseñador Mantenimiento Planta Perfil DISENO MAN. PLANTA [75].
3. **Itemplan Existente con Pre-Diseño Conforme (`RN-FIJ-001`):** La obra debe contar con la Estación 1 (Pre-Diseño) formalmente concluida y adjudicada (`subflujo_01_pre_diseno.md`).
4. **Disponibilidad de Expediente Técnico Digital:** Contar con archivos técnicos en formatos autorizados (`.dwg`, `.pdf`, `.zip`) conteniendo planos de trazado y memoria descriptiva.

### 2.2 Catálogos de Dominio Aplicables
* **Catálogo de Empresas Colaboradoras (`empresacolab`):** Entidades técnicas acreditadas para la elaboración de diseño de ingeniería.
* **Catálogo de Centrales y Nodos de Red (`central`):** Distribuidor principal (MDF) de cabecera y nodo secundario para enlaces de fibra óptica.
* **Catálogo de Entidades para Licencias (`entidad`):** Municipalidades provinciales, distritales, MTC, Ministerio de Cultura (CIRA/INC) y organismos ambientales (SEIA).
* **Catálogo de Partidas de Diseño y Baremos:** Baremos autorizados para replanteo, dibujo CAD y levantamiento topográfico.

### 2.3 Catálogo Maestro de 28 Estaciones Técnicas del Dominio Fija
La estación de Diseño oficial forma parte nuclear del Catálogo Maestro de 28 Estaciones homologadas en Red Fija:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|:---|:---|
| 01 | `PRE-DISEÑO` | Evaluación de viabilidad y cronograma de ingeniería |
| 02 | `DISEÑO` | Ingeniería oficial, planos y expediente técnico |
| 03 | `COAXIAL` | Red Coaxial HFC (Parámetro Amplificadores) |
| 04 | `OC COAXIAL` | Solicitud / Orden de Compra Coaxial |
| 05 | `FUENTE` | Alimentación de energía en campo |
| 06 | `FO` | Fibra Óptica (Tendido, empalmes y Trobas HFC) |
| 07 | `OC FO` | Solicitud / Orden de Compra Fibra Óptica |
| 08 | `ENERGIA` | Sistemas de fuerza y tableros de energía |
| 09 | `MULTIPAR` | Red de Cobre / Pares de abonado |
| 10 | `INST. TROBA` | Instalación de Trobadas HFC |
| 11 | `INTEGRACION TROBA` | Integración y comisión de Trobas |
| 12 | `PIN` | Planta Interna (Salas MDF / Core) |
| 13 | `PART. OPTICA` | Partidas de empalme y medición óptica |
| 14 | `UM` | Última Milla de cliente final |
| 15 | `AT. CLIENTE` | Atención técnica y acometida |
| 16 | `FO_ALIM` | Fibra Óptica Alimentadora |
| 17 | `FO_DIST` | Fibra Óptica Distribuidora |
| 18 | `ODF` | Distribuidor de Fibra Óptica (Optical Distribution Frame) |
| 19 | `RETIRO_CABLE` | Desmontaje y retiro de infraestructura en desuso |
| 20 | `RUTA FO` | Canalización y troncales de fibra óptica |
| 21 | `LICENCIA` | Gestión y seguimiento de autorizaciones municipales |
| 22 | `PERMISOS` | Permisos privados y servidumbres |
| 23 | `POSTES` | Postes y apoyos aéreos |
| 24 | `CANALIZACION` | Zanjado y ductería subterránea |
| 25 | `CAMARAS` | Cámaras y buzones de registro |
| 26 | `EQUIPOS` | Equipamiento activo y pasivo |
| 27 | `PRE LIQUIDACION` | Conciliación de obra ejecutada |
| 28 | `CERTIFICACION` | Aceptación definitiva y facturación |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad 1: Carga y Consulta de la Consola de Diseño
1. **Acceso al Hito de Diseño:** El usuario selecciona la Estación 2 (Diseño) desde la consola de gestión de obra (`pqt_gestionarObra`), invocando la vista mediante el enlace `/obtFormularioDiseno`.
2. **Validación de Parámetros:** El sistema verifica que la obra disponga del estado operativo habilitante y consulta antecedentes de pre-diseño, zonal y contratista asignada.
3. **Despliegue de Componentes:** Se presentan la grilla de estaciones (`#contTabla`), selectores de nodos y paneles de metrados técnicos.

### 3.2 Modalidad 2: Parametrización Técnica, Licencias y Carga de Planos
1. **Asignación de Nodos de Red:** El diseñador selecciona el Nodo Principal (`#selectCentral`) y opcionalmente el Nodo Secundario de respaldo (`#selectCentral2`).
2. **Declaración de Metrados Físicos:** Se registran los metros lineales de tendido aéreo (`#metro_ten_aereo`), tendido subterráneo (`#metro_ten_subt`), número de cámaras nuevas (`#cant_camaras_nuevas`) y postes a instalar o apoyar (`#cant_postes_nuevos`, `#cant_postes_apoyo`).
3. **Identificación de Permisos y Licencias:** Se marcan las autorizaciones aplicables (`#chk_seia`, `#chk_mml_mtc`, `#chk_inc`) y se seleccionan las entidades correspondientes en el diálogo de asignación (`#selectEntidades`).
4. **Carga de Expediente Técnico:** El diseñador adjunta el expediente comprimido o planos digitales (`#filExpedienteDiseno`).

### 3.3 Modalidad 3: Generación de PO de Diseño y Aprobación Oficial
1. **Cuantificación de Baremos:** El sistema calcula las partidas de mano de obra de diseño correspondientes según el catálogo vigente.
2. **Emisión de Orden de Pedido:** Se genera la Orden de Trabajo de Diseño formal (`#btnGuardarDiseno`), asociando costos y compromisos contractuales (`RN-FIJ-004`).
3. **Dictamen de Aprobación Técnica:** El supervisor evalúa la consistencia de los planos y metrados (`RN-FIJ-011`), procediendo a registrar la aprobación oficial (`#btnAprobarDiseno`).
4. **Transición Transaccional de Ciclo de Vida:** El sistema valida la finalización de pre-diseño de todas las estaciones de la obra, actualizando el estado de la obra hacia la fase de Licencias o Ejecución de Obra.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Flujo Operacional de la Estación Diseño (Flowchart)

```mermaid
flowchart TD
    subgraph sub_acceso ["1. Acceso y Validación de Privilegios"]
        start_node(["🟢 Inicio: Clic en Estación Diseño en Barra de Gestión"])
        act_valida_permiso{"¿Usuario cuenta con Permiso DB 204?"}
        act_deniega_acceso["🚫 Desplegar Notificación de Permiso Denegado"]
        act_carga_datos["📥 Recuperar Antecedentes Técnicos de la Obra"]
    end

    subgraph sub_parametrizacion ["2. Parametrización Técnica y Expediente"]
        act_render_form["📋 Desplegar Formulario de Expediente y Grilla de Estaciones"]
        act_asigna_nodos["🏢 Seleccionar Nodo Principal y Nodo de Respaldo"]
        act_captura_metrados["📏 Ingresar Metrados de Tendido, Cámaras y Postes"]
        act_declara_licencias["📜 Declarar Requerimientos de Licencias y Entidades"]
        act_adjunta_planos["📎 Adjuntar Planos Técnicos en Formato CAD, PDF o ZIP"]
    end

    subgraph sub_aprobacion ["3. Dictamen y Transición Transaccional"]
        act_valida_expediente{"¿Expediente técnico y metrados completos?"}
        act_notifica_incompleto["⚠️ Notificar Campos Faltantes o Archivo Inválido"]
        act_emite_po["💰 Generar Orden de Trabajo de Mano de Obra de Diseño"]
        act_supervision{"¿Supervisor emite dictamen conforme?"}
        act_observa_diseno["📝 Registrar Observaciones Técnicas para Corrección"]
        act_transiciona_obra["💾 Registrar Aprobación Oficial y Transicionar Estado de Obra"]
        end_node(["🔴 Fin: Diseño Aprobado y Transicionado a Licencias u Obra"])
    end

    start_node --> act_valida_permiso
    act_valida_permiso -- "No" --> act_deniega_acceso
    act_valida_permiso -- "Sí" --> act_carga_datos
    act_carga_datos --> act_render_form

    act_render_form --> act_asigna_nodos
    act_asigna_nodos --> act_captura_metrados
    act_captura_metrados --> act_declara_licencias
    act_declara_licencias --> act_adjunta_planos

    act_adjunta_planos --> act_valida_expediente
    act_valida_expediente -- "No" --> act_notifica_incompleto
    act_notifica_incompleto --> act_captura_metrados
    act_valida_expediente -- "Sí" --> act_emite_po

    act_emite_po --> act_supervision
    act_supervision -- "No" --> act_observa_diseno
    act_observa_diseno --> act_captura_metrados
    act_supervision -- "Sí" --> act_transiciona_obra
    act_transiciona_obra --> end_node
```

### 4.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Proyectista as Proyectista EECC (Perfil EECC DISENO [19])
    actor Supervisor as Supervisor de Diseño (Perfil DISENO [9])
    participant Consola as Consola de Gestión de Obra
    participant Formulario as Formulario de Diseño
    participant Backend as Núcleo Transaccional PlanObra
    participant Maestro as Registro de Estados de Obra

    Proyectista ->> Consola: Clic en Estación 2: Diseño
    Consola ->> Formulario: Invocación de vista de diseño (/obtFormularioDiseno)
    Formulario ->> Backend: Validar Permiso DB 204 y consultar antecedentes de obra
    Backend -->> Formulario: Retornar datos de pre-diseño, zonal y contrata
    Formulario -->> Proyectista: Renderizar formulario dinámico y selectores
    Proyectista ->> Formulario: Registrar metrados, seleccionar nodos y adjuntar planos
    Proyectista ->> Formulario: Clic en botón Enviar Expediente (#btnGuardarDiseno)
    Formulario ->> Backend: Transmitir expediente técnico y generar PO de diseño
    Backend ->> Maestro: Registrar orden de trabajo y almacenar archivos técnicos
    Maestro -->> Backend: Confirmación de registro de expediente
    Backend -->> Formulario: Expediente registrado listo para revisión
    Supervisor ->> Formulario: Inspeccionar planos cargados y verificar baremos
    Supervisor ->> Formulario: Clic en botón Aprobar Diseño (#btnAprobarDiseno)
    Formulario ->> Backend: Emitir aprobación oficial de diseño de red
    Backend ->> Maestro: Actualizar estado de estación y transicionar obra a Licencias u Obra
    Maestro -->> Backend: Transición de ciclo de vida confirmada
    Backend -->> Formulario: Notificación de aprobación conforme
    Formulario -->> Supervisor: Desplegar confirmación y avanzar barra de gestión
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Selectores y Campos del Formulario
| Control / Identificador DOM | Tipo de Control | Descripción Funcional | Origen de Datos / Validación |
|---|---|---|---|
| `#selectCentral` | Selector Desplegable | Selecciona el Nodo Principal o central MDF de alimentación de red | Catálogo maestro de centrales técnicas |
| `#selectCentral2` | Selector Desplegable | Selecciona el Nodo Secundario para redundancia o respaldo óptico | Catálogo maestro de centrales técnicas |
| `#metro_ten_aereo` | Campo Numérico | Metrado en metros lineales de tendido de cableado aéreo | Valor decimal positivo mayor o igual a cero |
| `#metro_ten_subt` | Campo Numérico | Metrado en metros lineales de tendido subterráneo o canalización | Valor decimal positivo mayor o igual a cero |
| `#cant_camaras_nuevas` | Campo Numérico | Cantidad de cámaras de concreto nuevas a construir en ruta | Valor entero positivo mayor o igual a cero |
| `#cant_postes_nuevos` | Campo Numérico | Cantidad de postes nuevos a colocar en vía pública | Valor entero positivo mayor o igual a cero |
| `#cant_postes_apoyo` | Campo Numérico | Cantidad de postes existentes de terceros a emplear para apoyo | Valor entero positivo mayor o igual a cero |
| `#filExpedienteDiseno` | Selector de Archivo | Permite cargar los planos técnicos y memoria descriptiva de ingeniería | Obligatorio; extensiones autorizadas: `.pdf`, `.dwg`, `.zip` |
| `#btnGuardarDiseno` | Botón de Acción | Confirma y envía el expediente de diseño para cálculo de PO y revisión | Disparador de registro preliminar |
| `#btnAprobarDiseno` | Botón de Acción Principal | Concede la aprobación técnica final del diseño oficial de red | Disparador de transición a fase de Licencias u Obra |

### 5.2 Controles de Selección de Licencias y Permisos
| Control / Identificador DOM | Tipo de Control | Descripción Funcional | Uso Operativo |
|---|---|---|---|
| `#chk_seia` | Selector de Casilla | Marca requerimiento de certificación ambiental SEIA | Determina trámite ambiental |
| `#chk_mml_mtc` | Selector de Casilla | Marca requerimiento de autorización de vía MML o MTC | Determina trámite vial |
| `#chk_inc` | Selector de Casilla | Marca requerimiento de certificación arqueológica CIRA / INC | Determina trámite cultural |
| `#selectEntidades` | Grilla de Selección | Permite asociar las municipalidades o entidades administradoras | Asignación de expedientes de permiso |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Falta adjuntar plano o expediente técnico | `MSG-FIJ-023A` | `FILE_MISSING` | Proyectos e Ingeniería Red Fija | Bloquea la acción y exige el archivo | "Debe adjuntar el archivo de planos de diseño técnico." |
| Extensión de archivo de planos inválida | `MSG-FIJ-023B` | `INVALID_FORMAT` | Control Documentario | Rechaza el documento y limpia el control | "Solo se admiten planos en formatos DWG, PDF o ZIP." |
| Metrado de diseño no especificado o en cero | `MSG-FIJ-023C` | `MEASURE_ERROR` | Proyectos e Ingeniería Red Fija | Bloquea el cálculo y alerta al usuario | "El metrado de diseño debe ser un valor numérico mayor a cero." |
| Intento de acceso sin Permiso DB 204 | `MSG-FIJ-023D` | `ERR_AUTH_FORBIDDEN` | Seguridad y Accesos TI | Denegación de acceso y renderizado restrictivo | "No cuenta con los permisos necesarios para acceder al módulo de Diseño." |
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-023E` | `REDIRECT_LOGIN` | Seguridad y Accesos TI | Redirección forzosa al inicio de sesión | "Su sesión ha expirado, ingrese nuevamente!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` - Auditoría Transaccional Obligatoria:** Todo registro de metrados, reemplazo de planos o aprobación técnica de diseño debe persistirse inmutablemente con identificación de usuario y fecha en la bitácora corporativa.
* **`RN-GLO-002` - Prerrequisito de Autenticación y Rol Activo:** El acceso y tramitación en el formulario exige sesión activa y posesión del Permiso DB `204` en el árbol de seguridad.
* **`RN-FIJ-001` - Validación de Ítem Plan y Estado Operativo:** La estación de Diseño solo puede operar sobre obras que cuenten con Pre-Diseño debidamente validado y adjudicado conforme.
* **`RN-FIJ-004` - Control Presupuestal de Órdenes de Trabajo:** El valor cuantificado para la Orden de Trabajo de Diseño debe respetar estrictamente los baremos contractuales y partidas de mano de obra autorizadas.
* **`RN-FIJ-011` - Flujo Directo de Planta Interna (PIN):** En proyectos de Planta Interna, el diseño oficial certifica la distribución física en distribuidores (ODF) y escalerillas sin requerir autorizaciones de servidumbre en vía pública.
* **`RN-FIJ-2045` - Bloqueo por Parada de Reloj Activa:** Si la obra presenta una solicitud activa de Parada de Reloj pendiente de aprobación (`hasParadaReloj > 0`), la interfaz bloquea preventivamente la aprobación del diseño mostrando el estado `"PARADA DE RELOJ PDT"`.
* **`RN-FIJ-2047` - Condición de Liquidación en Cascada Madre - Hijos:** En estructuras de Itemplan Madre con obras Hijas (`pan_planobra_hijo`), la liquidación del diseño del Itemplan Madre únicamente se desencadena cuando la verificación de estaciones (`existenAunEnPreDiseno`) confirme que la totalidad de los Itemplans Hijos han completado y liquidado su pre-diseño (`count == 0`).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Elaboración y Aprobación de Diseño Oficial de Red (`HU-FIJ-023`)
* **Propósito Operativo:** Administrar la formulación técnica, captura de metrados, carga de planos de trazado y aprobación oficial del expediente de diseño para habilitar la tramitación de permisos o la ejecución de obra.
* **Criterios de Entrada:** Selección de la Estación 2 (Diseño) en un Itemplan con Pre-Diseño adjudicado conforme y usuario con Permiso DB `204`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar privilegios RBAC de acceso al formulario de diseño.
  - Verificar que la obra no cuente con Parada de Reloj pendiente de aprobación (`RN-FIJ-2045`).
  - Verificar la inclusión obligatoria de expediente en formato compatible (`.dwg`, `.pdf`, `.zip`) y metrados físicos coherentes (`MSG-FIJ-023A`, `MSG-FIJ-023B`, `MSG-FIJ-023C`).
  - Cuantificar las partidas técnicas de mano de obra y emitir la Orden de Trabajo de Diseño asociada (`RN-FIJ-004`).
  - Recibir el dictamen de supervisión técnica, verificar la finalización de pre-diseño de las estaciones de la obra y registrar la aprobación oficial (`RN-FIJ-011`, `RN-FIJ-2047`).
  - Actualizar el estado del ciclo de vida de la obra hacia la fase de Licencias o Ejecución física (`RN-FIJ-001`).
* **Resultado y Efecto de Negocio:** Expediente técnico validado, métricas físicas persistidas en `diseno_planobra_cluster`, Orden de Trabajo de Diseño expedida y obra habilitada para gestión de licencias municipales o inicio de construcción.
* 📌 *Traza Legacy de Verificación:* Endpoint `/obtFormularioDiseno` y endpoint de ejecución `/ejecutarPqtDiseno` en controlador `cf_pqt_obra_diseno/C_pqt_diseno.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Estación 3: En Licencia (`subflujo_03_en_licencia.md` / `HU-FIJ-024`):** Consume los metrados y planos de trazado aprobados para tramitar las autorizaciones de apertura de zanja y ocupación de vía ante municipalidades.
2. **Estación 5: En Obra SIOM (`subflujo_05_en_obra_siom.md`):** Recibe las especificaciones de ingeniería y lista de materiales para el replanteo y despliegue físico en terreno.
3. **Motor de Liquidación de Obras (`/liquidacion`):** Utiliza los metrados de tendido aéreo y subterráneo capturados en `diseno_planobra_cluster` para auditar desviaciones durante la liquidación de Mano de Obra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Aprobación Exitosa de Diseño Oficial (Happy Path)
* **Dado que** un Supervisor de Diseño con Permiso DB `204` accede a la Estación 2 de un Itemplan con Pre-Diseño debidamente concluido,
* **Cuando** valida los planos técnicos adjuntos, comprueba los metrados de tendido y acciona el botón `#btnAprobarDiseno`,
* **Entonces** el sistema registra la aprobación oficial, cuantifica la Orden de Trabajo de Diseño y transiciona el Itemplan hacia la estación de Licencias o Inicio de Obra.

#### Escenario 2: Bloqueo por Falta de Adjunto de Planos Técnicos
* **Dado que** un Proyectista de Red intenta remitir el expediente de diseño sin adjuntar el archivo de planos en `#filExpedienteDiseno`,
* **Cuando** acciona el botón de guardar expediente (`#btnGuardarDiseno`),
* **Entonces** el sistema bloquea la transacción y presenta la alerta de validación `"Debe adjuntar el archivo de planos de diseño técnico."` (`MSG-FIJ-023A`).
