---
flow_id: "FL-FIJ-RT-GETVALIDARCOTIZACIONPEX"
name: "Flujo Oficial de Validar Cotización Mayorista PEX"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 420
permission_parent_id: 230
module_id: 2
route: "/getValidarCotizacionPex"
legacy_controller: "cf_cotizacion_smart/C_validar_cotizacion_pex"
legacy_view: "vf_cotizacion_smart/v_validar_cotizacion_pex"
legacy_model: "mf_cotizacion_smart/m_validar_cotizacion_smart"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-043"
participants:
  - "GESTOR MAYORISTA (ID: 95)"
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PEX / PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Flujo Oficial de Validación de Cotización Mayorista PEX (`/getValidarCotizacionPex`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETVALIDARCOTIZACIONPEX`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion_smart/C_validar_cotizacion_pex.php`  
> **Permiso ID:** `420` (Padre: `224`, Módulo: `2`) | **Ruta:** `/getValidarCotizacionPex`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-043`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`, `RN-FIJ-020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Cotización Mayorista PEX** (`/getValidarCotizacionPex`) norma la revisión técnica, control presupuestal y dictamen formal de las propuestas de cotización de infraestructura de planta externa (PEX) para proyectos del segmento de clientes Mayoristas y operadores de telecomunicaciones en compartición de red.

Permite a los gestores mayoristas de Telefónica y validadores técnicos PEX auditar los expedientes en evaluación económica, verificar los metrados de tendido de fibra, ductería, empalmes y cámaras, revisar los sustentos técnicos y planos de canalización georreferenciados (KML), y formalizar el dictamen resolutivo:
- **Aprobación de Cotización Mayorista:** Conmuta el estado a `COTIZACION APROBADA`, asienta la reserva de inversión en la PEP correspondiente y genera automáticamente la solicitud de emisión de Orden de Compra Capex hacia SAP ERP.
- **Rechazo de Cotización Mayorista:** Devuelve la propuesta a la empresa colaboradora (EECC) con las observaciones técnicas normadas para su reformulación, reseteando a estado pendiente.

### 1.2 Actores Responsables del Módulo
- **Gestor Mayorista / Validador PEX (ID: 95 / 51):** Rol facultado para auditar la consistencia de precios unitarios según acuerdos marco mayoristas, inspeccionar la planimetría KML y emitir el dictamen vinculante (Aprobación o Rechazo).
- **Jefe de Obra EECC (ID: 91):** Formula la cotización PEX, adjunta memoria descriptiva, planos de tendido y subsana observaciones en caso de devolución.
- **HubLean Core / Orquestador:** Valida permisos RBAC (Permiso DB 420), procesa la transacción atómica, gestiona la reserva presupuestal y emite eventos hacia SAP ERP.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/dominios/usuarios.md`](../../../../01_glosario/dominios/usuarios.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR MAYORISTA / VALIDADOR PEX | JEFE DE OBRA EECC | HubLean Core / Backend |
| :--- | :---: | :---: | :---: |
| **1. Consulta y Filtrado de Bandeja Mayorista (/getValidarCotizacionPex)** | **A / R** | - | **C** (Valida Permiso DB 420) |
| **2. Inspección Técnica de Planimetría y Archivos KML** | **A / R** | - | **A** (Sirve archivos de sustento) |
| **3. Ejecutar Aprobación de Cotización Mayorista y Disparo de OC** | **A / R** | **I** (Notificado de aprobación) | **A / R** (Transacciona estado y emite solicitud OC SAP) |
| **4. Ejecutar Rechazo de Cotización Mayorista con Observaciones** | **A / R** | **I** (Recibe expediente para recotizar) | **A / R** (Conmuta estado y registra log de rechazo) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane

| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor Mayorista / Validador PEX | `ID: 95 - GESTOR MAYORISTA` | **A / R** | `fija:cotizacion_mayorista:validate` |
| `sub_eecc` | Contratista | `ID: 91 - JEFE DE OBRA EECC` | **I** | `fija:cotizacion_mayorista:view` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:cotizacion_mayorista:orchestrate` |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno, Seguridad y Sesión
1. **Autenticación Obligatoria (`RN-GLO-002`):** Sesión corporativa activa del usuario (`usernameSession` / `idPersonaSession`) o token Bearer JWT válido.
2. **Autorización RBAC (`RN-GLO-001`):** Asignación mandatoria del Permiso DB `420` adscrito al permiso agrupador `224` y módulo paquetizado `2`.
3. **Estado Operativo del Expediente (`RN-FIJ-001`):** La obra debe registrar una cotización mayorista en estado `COTIZADO / EN REVISION` remitida por la EECC.
4. **Presupuesto y Planimetría PEX (`RN-FIJ-015` / `RN-FIJ-002`):** Todo expediente mayorista debe contar con sustentos de planimetría georreferenciada (archivo KML) y validar consistencia con baremos mayoristas.

### 2.2 Catálogos de Dominio y Matriz de Transición de Estados

#### Catálogo de Parámetros Maestros
| Catálogo / Parámetro | Tabla BD Origen | Campo Clave | Descripción y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **Subproyectos PEX** | `subproyecto` | `idSubProyecto`, `subProyectoDesc` | Tipologías de planta externa mayorista (ej. Bucle PEX, Enlaces Mayoristas). |
| **Empresas Colaboradoras** | `empresacolab` | `idEmpresaColab`, `empresaColabDesc` | Contratas homologadas para despliegue de infraestructura de red compartida. |
| **Baremos y Precios Unitarios** | `planobra_cluster` | `idCluster`, `costo_total` | Matriz de costos baremados y partidas de obra civil y fibra óptica. |

#### Matriz de Transición de Estados del Expediente
| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Validación |
| :--- | :--- | :--- | :--- |
| `COTIZADO / EN REVISION` | Aprobación por Validador PEX | `COTIZACION APROBADA` | Costos dentro de baremos mayoristas; dispara solicitud OC en SAP (`RN-FIJ-002`, `RN-FIJ-019`). |
| `COTIZADO / EN REVISION` | Rechazo por discrepancias | `PDT COTIZACION` | Devolución a la contrata con observaciones normadas obligatorias (`RN-FIJ-020`). |
| `COTIZACION APROBADA` | Generación de OC en SAP | `EN OBRA` | Habilitación para apertura de Itemplan y despliegue físico de fibra. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad 1: Consulta y Filtrado de Cotizaciones Mayoristas PEX
1. El operador accede a `/getValidarCotizacionPex`. El sistema comprueba credenciales y perfil de cotizaciones mayoristas.
2. Se despliegan los filtros superiores de búsqueda:
   - **Operador / Cliente Mayorista:** Selector del operador solicitante de la compartición de red.
   - **Subproyecto PEX:** Desplegable del subproyecto de planta externa.
   - **Empresa Colaboradora (EECC):** Contrata encargada de la formulación técnica.
   - **Zonal:** Demarcación territorial operativa.
   - **Rango de Fechas:** Intervalo temporal de envío de cotizaciones.
3. Al pulsar `BUSCAR`, se consulta la base de datos y se renderiza la grilla interactiva `#data-table` con información de metrados, costos MO/MAT, costo total valorizado, central MDF y estado actual del expediente.

### 3.2 Modalidad 2: Inspección Técnica de Planimetría y Sustentos PEX
1. El gestor selecciona una cotización en grilla para auditar el detalle técnico.
2. Examina las partidas paquetizadas de obra civil (canalización, cámaras) y tendido de cable óptico de alta densidad.
3. Pulsa el botón de descarga documental para obtener y visualizar:
   - Archivo de trazado georreferenciado KML con la ruta proyectada de fibra.
   - Perfiles de canalización y memoria técnica descriptiva.
4. Contrasta los metrados solicitados contra las capacidades de infraestructura existente en la zona.

### 3.3 Modalidad 3: Dictamen de Validación y Generación de Solicitud de OC
El gestor emite su resolución formal mediante dos caminos excluyentes:
- **Aprobación Conforme (`validarCotizacion`):**
  - Confirma que los precios y metrados se ajustan a los baremos marco mayoristas.
  - El sistema procesa la aprobación presupuestal, actualiza el estado del expediente a `COTIZACION APROBADA`, asienta la bitácora inmutable en `log_cotizacion_ind` y genera la solicitud de Orden de Compra Capex hacia SAP ERP garantizando la integridad de las tablas maestras.
  - Emite `MSG-FIJ-846` y refresca la bandeja retirando el expediente evaluado.
- **Rechazo Documentado (`rechazarCotizacion`):**
  - Abre ventana modal de rechazo que exige el ingreso obligatorio de observaciones técnicas detalladas.
  - Al confirmar, el sistema resetea el estado a `PDT COTIZACION`, asienta las observaciones en bitácora de auditoría y devuelve el expediente a la bandeja de la EECC para su recotización (`MSG-FIJ-847`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Nativo)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Filtrado"]
        st_start(["🟢 Inicio: Acceso a Consola Mayorista PEX (/getValidarCotizacionPex)"]) --> act_permiso["Verificar Autenticación y Perfil de Cotización Mayorista"]
        act_permiso --> act_filtros["Aplicar Filtros: Operador, Subproyecto PEX, EECC, Zonal"]
        act_filtros --> act_consulta["Consultar Cotizaciones Mayoristas en Base de Datos"]
        act_consulta --> act_grilla["Desplegar Grilla Interactiva #data-table con Costos PEX"]
    end

    subgraph sub_gestor ["2. Gestor Mayorista / Validador PEX"]
        act_grilla --> act_inspeccion["Auditar Metrados, Partidas Baremos y Descargar Archivo KML"]
        act_inspeccion --> gw_decision{"❓ Decisión de Dictamen<br>(Gestor Mayorista PEX)"}

        %% Opción Aprobar
        gw_decision -- "Aprobar Cotización" --> act_click_app["Seleccionar Cotización y Confirmar Aprobación"]
        act_click_app --> act_proc_app["Disparar Aprobación Presupuestal"]

        %% Opción Rechazar
        gw_decision -- "Rechazar Cotización" --> act_modal_rec["Desplegar Modal de Rechazo e Ingresar Observaciones"]
        act_modal_rec --> act_confirm_rec["Confirmar Rechazo con Justificación Técnica"]
        act_confirm_rec --> act_proc_rec["Disparar Devolución con Observaciones"]
    end

    subgraph sub_backend ["3. HubLean Core / Backend"]
        %% Impacto Aprobación
        act_proc_app --> act_db_app["Actualizar estado a COTIZACION APROBADA<br>Asentar bitácora en log_cotizacion_ind<br>Generar Solicitud de OC Capex hacia SAP ERP<br>Consolidar cambios en base de datos"]
        act_db_app --> end_app(["🔴 Cotización Mayorista Aprobada y Solicitud OC Generada"])

        %% Impacto Rechazo
        act_proc_rec --> act_db_rec["Resetear estado a PDT COTIZACION<br>Asentar observaciones normativas en log_cotizacion_ind<br>Reabrir expediente para recotización de la contrata"]
        act_db_rec --> end_rec(["🔴 Cotización Mayorista Devuelta a la EECC"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Mayorista / Validador PEX
    participant UI as Consola Web (/getValidarCotizacionPex)
    participant BE as Backend Controller (C_validar_cotizacion_pex)
    participant DB as Repositorio Base de Datos (planobra / cotizacion)
    participant SAP as Sistema SAP ERP
    actor EECC as Empresa Colaboradora (EECC)

    Gestor->>UI: 1. Accede a la consola mayorista PEX
    UI->>BE: 2. Solicitar carga de consola y filtros mayoristas
    BE->>DB: 3. Validar sesión y Permiso DB 420 (Padre 230, Módulo 2)
    DB-->>BE: 4. Permisos confirmados
    BE->>DB: 5. Consultar cotizaciones mayoristas pendientes
    DB-->>BE: 6. Retorna dataset de expedientes PEX
    BE-->>UI: 7. Renderizar grilla interactiva #data-table
    
    alt Aprobación y Disparo de Solicitud OC (RN-FIJ-002, RN-FIJ-019)
        Gestor->>UI: 8. Selecciona cotización conforme y pulsa "Validar Propuesta"
        UI->>BE: 9. Transmitir aprobación presupuestal (idCotizacion, montos)
        BE->>DB: 10. Persistir aprobación y actualizar expediente
        BE->>DB: 11. Actualizar estado a COTIZACION APROBADA
        BE->>DB: 12. Insertar bitácora en log_cotizacion_ind
        BE->>SAP: 13. Enviar solicitud de creación de OC Capex
        SAP-->>BE: 14. Confirmación de recepción de solicitud OC
        BE->>DB: 15. Consolidar actualización transaccional de costos
        BE-->>UI: 16. Retornar respuesta exitosa (MSG-FIJ-846)
        UI-->>Gestor: 17. Desplegar alerta de éxito y refrescar grilla
    else Rechazo y Devolución a EECC (RN-FIJ-020)
        Gestor->>UI: 18. Selecciona cotización y pulsa "Rechazar Propuesta"
        UI->>Gestor: 19. Despliega modal exigiendo observaciones técnicas
        Gestor->>UI: 20. Ingresa justificación y confirma rechazo
        UI->>BE: 21. Transmitir rechazo con observaciones normativas
        BE->>DB: 22. Registrar observaciones técnicas y justificación
        BE->>DB: 23. Resetear estado a PDT COTIZACION
        BE->>DB: 24. Asentar observaciones y log de rechazo
        BE->>DB: 25. Consolidar reapertura de cotización para contrata
        BE-->>UI: 26. Retornar confirmación de devolución (MSG-FIJ-847)
        UI-->>Gestor: 27. Notificar rechazo y actualizar estado en pantalla
        Note over DB,EECC: El expediente retorna a la bandeja de la EECC para recotizar
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Formulario y Controles UI
- `cboOperador`: Selector desplegable de cliente u operador de telecomunicaciones mayorista.
- `cboSubProyectoPex`: Selector desplegable de subproyectos PEX asociados.
- `cboEmpresaColab`: Selector desplegable de empresas colaboradoras contratistas.
- `cboZonal`: Selector desplegable de demarcación territorial zonal.
- `txtFechaRango`: Control selector de rango de fechas de despacho de cotización.
- `btnBuscar`: Botón disparador de la consulta asíncrona hacia la base de datos.
- `#data-table`: Grilla interactiva DataTables para visualización de costos MO/MAT, metrados y estados.
- `modalRechazo`: Ventana modal interactiva con textarea obligatorio para el registro de observaciones técnicas de rechazo.
- `btnDescargarKml`: Control de descarga directa de planimetría georreferenciada KML y sustentos.

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion_smart/C_validar_cotizacion_pex.php`
- **Vista Legacy:** `vf_cotizacion_smart/v_validar_cotizacion_pex.php`
- **Modelo SQL Legacy:** `mf_cotizacion_smart/m_validar_cotizacion_smart.php`
- **Modelos Adicionales Vinculados:**
  - `mf_cotizacion/m_validar_cotizacion.php`: Gestión de estados de cotización y persistencia.
  - `mf_mantenimiento/m_subproy_pep_grafo.php`: Verificación de asignación de grafos y PEPs presupuestales.
  - `mf_plantaInterna/M_aprobacion_interna.php`: Validaciones de consistencia de planta interna y enlaces.
  - `mf_itemplan_madre/m_bandeja_adjudicacion.php`: Verificación de reglas de adjudicación territorial.
  - `mf_utils/m_utils.php`: Funciones utilitarias transversales y catálogos de soporte.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Caducidad de la sesión activa del usuario | `MSG-FIJ-841` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige al login bloqueando operaciones transaccionales | "Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión." |
| Perfil sin permiso asignado para módulo mayorista | `MSG-FIJ-842` | `Perfil sin autorización para cotizaciones mayoristas` | Seguridad y Accesos | Deniega el acceso a la consola de validación | "Acceso denegado: Se requiere Permiso DB 420 para validar cotizaciones mayoristas PEX." |
| Consulta sin registros que coincidan con filtros | `MSG-FIJ-843` | `VAL_NO_DATA_FOUND` | Validación Funcional | Muestra grilla vacía con indicación informativa | "No se encontraron cotizaciones mayoristas que coincidan con los filtros aplicados." |
| Intento de rechazo sin registrar motivo técnico | `MSG-FIJ-844` | `VAL_REJECTION_REASON_EMPTY` | Control Operativo | Bloquea confirmación y exige sustento obligatorio | "Debe ingresar una observación detallada para proceder con el rechazo de la cotización." |
| Falla en la comunicación con servicio SAP ERP | `MSG-FIJ-845` | `ERR_SAP_COMMUNICATION` | Soporte Técnico / SAP | Alerta de timeout o error y preserva la pantalla | "Hubo problemas al comunicar la solicitud de Orden de Compra con SAP ERP." |
| Transacción atómica de aprobación completada | `MSG-FIJ-846` | `VALIDATION_SUCCESS` | Gestión de Operaciones | Emite confirmación de éxito y refresca grilla | "La cotización mayorista fue validada exitosamente y se generó la solicitud de OC." |
| Devolución a estado pendiente completada | `MSG-FIJ-847` | `REJECTION_SUCCESS` | Gestión de Operaciones | Notifica retorno a EECC y actualiza estado | "La cotización mayorista ha sido rechazada y devuelta a la empresa colaboradora." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso a la consola exige autenticación activa y asignación del Permiso DB 420 bajo el permiso padre 224 y módulo paquetizado 2.
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda aprobación o rechazo debe registrar usuario, fecha/hora y montos validados en bitácora inmutable (`log_cotizacion_ind`).
- **RN-FIJ-001 (Invariante de Estados de Itemplan):** Las cotizaciones mayoristas respetan la máquina de estados oficial de Red Fija, transitando desde `COTIZADO / EN REVISION` hasta `COTIZACION APROBADA` o `PDT COTIZACION`.
- **RN-FIJ-002 (Control de Presupuesto y Baremos Mayoristas):** La valorización debe contrastar las partidas contra el catálogo de precios y baremos acordados con operadores mayoristas.
- **RN-FIJ-015 (Validación Mandatoria de Planimetría PEX):** Todo proyecto mayorista exige la existencia y descarga de planos georreferenciados de canalización y tendido óptico en formato KML.
- **RN-FIJ-016 (Auditoría de Demarcación Zonal):** La asignación de la obra debe respetar la zonificación territorial y la empresa colaboradora homologada.
- **RN-FIJ-017 (Inmutabilidad de Propuestas Aprobadas):** Una vez aprobada la cotización y emitida la solicitud de OC, los valores económicos quedan estrictamente bloqueados contra edición.
- **RN-FIJ-018 (Consistencia de Cálculo Presupuestal):** El monto total valorizado equivale exactamente a la sumatoria del costo de materiales más el costo de mano de obra.
- **RN-FIJ-019 (Integración Bidireccional con SAP):** La aprobación gatilla la reserva presupuestal y la solicitud de emisión de Orden de Compra Capex en SAP ERP.
- **RN-FIJ-020 (Notificación Inmediata de Rechazo):** La devolución de un expediente alerta automáticamente a la contrata para su reformulación y reenvío prioritario.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se descompone en 1 historia atómica:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Procesamiento, Validación y Control de Cotizaciones Mayoristas PEX [HU-FIJ-043]
* **Propósito Operativo:** Proveer una consola centralizada para auditar cotizaciones de infraestructura de planta externa (PEX) para clientes y operadores mayoristas, inspeccionar metrados y planos de tendido georreferenciados (KML), y dictaminar su aprobación formal con emisión automática de solicitud de OC en SAP ERP o su rechazo documentado con devolución a la contrata.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor Mayorista / Validador PEX y Permiso DB 420. Criterios de filtrado opcionales por operador, subproyecto, EECC y zonal. Expediente en estado `COTIZADO / EN REVISION`.
* **Lógica de Decisión:** Consulta `planobra` y tablas de cotización filtrando por tipología mayorista, valida consistencia de precios unitarios contra acuerdos marco, permite revisar planos de canalización, y en aprobación actualiza estado a `COTIZACION APROBADA` disparando la solicitud de OC a SAP, o en rechazo resetea a `PDT COTIZACION` con registro obligatorio de observaciones técnicas.
* **Resultado y Efecto:** Formalización de la aprobación presupuestal con integración a SAP ERP o devolución documentada a la empresa colaboradora.
* 📌 *Traza Legacy:* Reemplaza `cf_cotizacion_smart/C_validar_cotizacion_pex/index`, `validarCotizacion`, `rechazarCotizacion` y la vista `v_validar_cotizacion_pex.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Sistema SAP ERP / Core Financiero:** Recibe la solicitud de creación de Orden de Compra Capex para reserva de presupuesto.
2. **Consola de Detalle de Obra (`/detallePI`):** Recibe las obras aprobadas para apertura formal del Itemplan e inicio de trabajos de tendido.
3. **Bandeja de Contratistas EECC:** Recibe las cotizaciones observadas en estado `PDT COTIZACION` para su reformulación y reingreso.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Aprobación Conforme de Cotización Mayorista PEX (Happy Path)**
  * **Dado que** el Gestor Mayorista accede con Permiso DB 420 a `/getValidarCotizacionPex`,
  * **Cuando** selecciona una cotización conforme y pulsa "Validar Propuesta",
  * **Entonces** el sistema actualiza el estado a `COTIZACION APROBADA`, genera la solicitud de OC hacia SAP ERP, emite `MSG-FIJ-846` y refresca la bandeja.

* **Escenario 2: Rechazo Documentado por Exceso de Metrado en Obra Civil**
  * **Dado que** el validador detecta metrados de canalización que exceden la factibilidad aprobada,
  * **Cuando** abre el modal de rechazo, digita la justificación técnica obligatoria y confirma la acción,
  * **Entonces** el sistema devuelve la cotización a estado `PDT COTIZACION`, emite `MSG-FIJ-847` y notifica a la contratista para subsanación.

* **Escenario 3: Descarga y Visualización de Planos de Recorrido KML**
  * **Dado que** el gestor requiere auditar la traza de tendido óptico,
  * **Cuando** hace clic en el enlace de visualización de plano en la grilla,
  * **Entonces** el sistema descarga el archivo KML georreferenciado permitiendo comprobar la ruta proyectada de fibra.

---

## 9. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Validador CoE | Reestructuración canónica integral a 8 secciones según SKILL.md: preservación del contexto humano operativo (modalidades 3.1 a 3.3, auditoría de planimetría KML, matriz de transición de estados y dictamen aprobatorio/rechazo), matriz RACI, diagramas Mermaid estandarizados, matriz SSOT de excepciones (`MSG-FIJ-841` a `847`), reglas de negocio (`RN-GLO-001`, `002`, `RN-FIJ-001`, `002`, `015..020`), y alineación INVEST 1:1 con 5 ejes operativos para microhistoria (`HU-FIJ-043`). |
