---
flow_id: "FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL"
name: "Flujo Administrativo: Atención Masiva de Solicitudes de Orden de Compra Grupal (/SolicitudOcBolsa/atencionMasiva)"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-085"
    - "HU-MAS-086"
    - "HU-MAS-087"
  antecessor_stories:
    - "HU-MAS-043"
    - "HU-MAS-047"
  successor_stories: []
legacy_trace:
  route: "SolicitudOcBolsa/atencionMasiva"
  permission_db_id: 452
  controller: "controllers/cf_solicitud_oc_bolsa/C_atencion_solicitud_oc_bolsa.php"
  view: "views/vf_solicitud_oc_bolsa/v_atencion_solicitud_oc_bolsa.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/jquery.numeric/jquery.numeric-min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-021"
  - "RN-MAS-022"
  - "RN-MAS-023"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Atención Masiva de Solicitudes de Orden de Compra Grupal (`/SolicitudOcBolsa/atencionMasiva`)

> **Identificador:** `FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL`  
> **Propósito Operativo:** Gobernar la ingesta en lote, validación financiera multicriterio, conciliación de montos SAP y liquidación transaccional masiva de Solicitudes de Orden de Compra en modalidad Grupal / Bolsa de Compras (`solicitud_oc_bolsa`) para Más Despliegue. Coordina la imputación formal de Cesta, Orden de Compra y Costo SAP en tres modalidades operativas (Creación, Edición y Anulación), disparando la regla de herencia directa Fast-Track (`RN-MAS-021`) para promover de forma automática las obras hijas en aprobación directamente hacia el estado `EN OBRA`.  
> **Ruta Legacy de Acceso:** `/SolicitudOcBolsa/atencionMasiva` (Parámetro: `tipoSol` `1: Creación`, `2: Edición`, `4: Anulación` | Permiso DB: `452` - *Bandeja Orden Compra Grupal*, Módulo Padre DB: `451` - *Orden De Compra IP Grupal*)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación y Compras  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Administrar de manera integral el proceso de carga batch y conciliación financiera de las solicitudes de Órdenes de Compra en modalidad de **Bolsa de Compras (Itemplan Grupal)** procesadas por el equipo de **GETEC (Gestión Económica / Finanzas)** ante SAP ERP.

El módulo recibe como parámetro obligatorio la tipología de atención (`tipoSol`) y procesa plantillas estructuradas de Excel (`.xls`, `.xlsx`), gobernando:
1. **MODALIDAD 1: ATENCIÓN MASIVA DE CREACIÓN OC (`tipoSol = 1`):** Carga de Cesta, Número oficial de Orden de Compra y Costo SAP para solicitudes de bolsa en estado `PENDIENTE`. Exige unicidad estricta de la OC tanto dentro del archivo como en la base de datos (`planobra_bolsa` / `solicitud_oc_bolsa`), verificando margen de tolerancia en soles ($\le 1.00$ PEN / margen 0.05, `RN-MAS-023`). Al atenderse, promueve el contenedor macro a `EN OBRA` y ejecuta el mecanismo **Fast-Track (`RN-MAS-021`)**: recupera todas las obras hijas vinculadas en estado `EN APROBACIÓN`, les genera su código correlativo de solicitud, hereda la OC y Cesta de la bolsa, y las transiciona directamente a **`EN OBRA`** (bypass de la fase `PDT. OC`).
2. **MODALIDAD 2: ATENCIÓN MASIVA DE EDICIÓN OC (`tipoSol = 2`):** Carga masiva de variaciones presupuestarias y nuevo Costo SAP para bolsas en estado pendiente de edición. Hereda la Cesta y OC originales, actualiza `costo_sap` en la solicitud de bolsa, audita en `log_solicitud_oc_bolsa` y transiciona el contenedor `planobra_bolsa` a `TERMINADO`.
3. **MODALIDAD 4: ATENCIÓN MASIVA DE ANULACIÓN OC (`tipoSol = 4`):** Procesamiento de anulaciones de compras para bolsas desestimadas, removiendo el número de OC (`orden_compra = null`), persistiendo la auditoría delta en `log_planobra_bolsa_auditoria` y regularizando la solicitud a `ATENDIDO` (`estado = 2`).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Móvil Telefónica | HubLean (Sistema Orquestador) | SAP ERP (Sistema Financiero) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso y Validación de Parámetro tipoSol** | **A / R** | I | **S** (Valida tipoSol IN [1,2,4]) | - |
| **2. Carga y Parseo de Plantilla Excel** | **A / R** | - | **R** (Valida Tipos MIME y Filas) | - |
| **3. Validación de Negocio, Márgenes y Unicidad** | **A / R** | - | **R** (Tolerancia 0.05 / Unicidad OC) | - |
| **4. Liquidación Transaccional de la Bolsa** | **A / R** | I | **R** (Actualiza solicitud_oc_bolsa a ATENDIDO) | **R** (Fuente de OC/Cesta) |
| **5. Herencia Fast-Track de Obras Hijas (RN-MAS-021)** | I | **A / R** | **R** (Despacho a EN OBRA e Imputación) | I |
| **6. Derivación de Producto OPEX (Contrato Marco TDP)** | I | I | **R** (Mapeo cuenta_x_producto si contrato=1) | - |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Validación de Entrada y Control RBAC"]
        start_node(["🟢 Inicio: Acceso a /SolicitudOcBolsa/atencionMasiva"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_tipo{"❓ ¿tipoSol IN [1, 2, 4]?"}
        check_tipo -- "No" --> redirect_login
        check_tipo -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 452?"}
        check_permiso -- "No" --> redirect_login
        check_permiso -- "Sí" --> render_ui["📋 Renderizar Interfaz: v_atencion_solicitud_oc_bolsa"]
    end

    subgraph S2 ["2. Carga y Pre-validación de Archivo Excel"]
        render_ui --> select_file["👆 Seleccionar Archivo Excel (.xls, .xlsx)"]
        select_file --> upload_file["👆 Clic en Procesar Archivo (procesarFile)"]
        upload_file --> validate_mime{"❓ ¿MIME Type Excel Válido?"}
        validate_mime -- "No" --> alert_mime_err["⚠️ Alerta: Sólo archivos tipo excel (.xls, .xlsx)"]
        validate_mime -- "Sí" --> parse_rows["⚙️ Parsear Filas y Mapear Columnas"]
        parse_rows --> fetch_bulk_data["⚙️ Consultar Solicitudes y OC Activas en BD"]
        fetch_bulk_data --> evaluate_rules["⚙️ Validar Código 14 chars, Estado PENDIENTE, flg_quiebre=0, Tolerancia y Unicidad"]
        evaluate_rules --> render_grid["📊 Renderizar Grilla Previa: Total Registros y Errores"]
    end

    subgraph S3 ["3. Procesamiento Transaccional de Atención"]
        render_grid --> check_valid_records{"❓ ¿Existen Registros Válidos?"}
        check_valid_records -- "No" --> block_atencion["🔴 Inhabilitar Botón Guardar Data"]
        check_valid_records -- "Sí" --> click_atender["👆 Clic en Guardar / Atender Masivo (atenderMasivo)"]
        click_atender --> exec_trans["⚙️ Iniciar Transacción DB (trans_begin)"]
        exec_trans --> update_solicitud["⚙️ Actualizar solicitud_oc_bolsa (estado = 2 [ATENDIDO]) e Insertar Log"]
        update_solicitud --> update_bolsa["⚙️ Actualizar planobra_bolsa según tipoSol (EN OBRA / TERMINADO / Anulación)"]
        update_bolsa --> check_fast_track{"❓ ¿tipoSol == 1 (Creación)?"}
        check_fast_track -- "No" --> commit_trans["⚙️ Confirmar Transacción (trans_commit)"]
        check_fast_track -- "Sí" --> run_fast_track["⚙️ Ejecutar procesarHijosBolsa (RN-MAS-021)"]
        run_fast_track --> promote_children["⚙️ Hijos EN APROBACION -> EN OBRA, Asignar OC/Cesta/PEP2/CECO"]
        promote_children --> commit_trans
        commit_trans --> notify_success["✅ Notificación: Todos los registros fueron procesados correctamente"]
    end

    alert_mime_err --> render_ui
    block_atencion --> end_node(["🔴 Fin: Carga Detenida"])
    notify_success --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC (Finanzas)
    participant UI as Consola Web (/SolicitudOcBolsa/atencionMasiva)
    participant Core as Backend HubLean (C_atencion_solicitud_oc_bolsa)
    participant ModelSol as SolicitudBolsa_model
    participant ModelPlan as PlanobraBolsa_model
    participant ModelPI as m_planobra_pi
    participant DB as Aurora PostgreSQL (DB)

    Note over GETEC,UI: Fase 1: Carga y Parseo del Archivo Excel
    GETEC->>UI: 1. Adjunta plantilla Excel y pulsa "Procesar Archivo"
    UI->>Core: 2. POST /SolicitudOcBolsa/procesarFile (file, tipoSolicitud)
    Core->>Core: 3. Validar sesión y MIME Type Excel
    Core->>ModelSol: 4. getSolicitudesByCodigos(codigosSolicitud)
    ModelSol->>DB: 5. SELECT solicitudes coincidentes
    DB-->>ModelSol: 6. Dataset solicitudes
    Core->>ModelSol: 7. getOrdenesCompraActivas(ordenesExcel)
    ModelSol->>DB: 8. SELECT OC existentes en planobra_bolsa
    DB-->>ModelSol: 9. Dataset OC activas
    Core->>Core: 10. Evaluar reglas: Código 14 car., PENDIENTE, flg_quiebre=0, Tolerancia 0.05, Unicidad OC
    Core-->>UI: 11. Retorna JSON { error: 0, arrayTotal: [...], arrayValido: [...] }
    UI->>UI: 12. Renderiza grilla de previsualización y habilita botón "Guardar Data"

    Note over GETEC,UI: Fase 2: Ejecución Transaccional Atómica y Fast-Track
    GETEC->>UI: 13. Clic en "Guardar / Atender Masivo"
    UI->>Core: 14. POST /SolicitudOcBolsa/atenderMasivo (arrayDataFile, tipoSolicitud)
    Core->>DB: 15. trans_begin()

    loop Por cada registro válido en lote
        Core->>ModelSol: 16. updateSolicitudOcBolsa(estado = 2 [ATENDIDO], OC, Cesta, Costo SAP)
        Core->>ModelPlan: 17. updatePlanobraBolsa(estadoplan_id = EN OBRA / TERMINADO)

        opt Si tipoSolicitud == 1 (Creación OC - Fast-Track RN-MAS-021)
            Core->>ModelPlan: 18. getDetalleIpHijosByIpBolsa(itemplan_bolsa, estado = EN APROBACIÓN)
            ModelPlan->>DB: 19. SELECT obras hijas en aprobación
            DB-->>ModelPlan: 20. Lista de obras hijas
            loop Por cada obra hija
                Core->>Core: 21. Generar código correlativo de solicitud hijo
                alt Imputación CAPEX (tipo_presupuesto == 1)
                    Core->>Core: 22. Asignar PEP 2
                else Imputación OPEX (tipo_presupuesto == 2)
                    Core->>Core: 23. Asignar CECO, Cuenta, Área Funcional y Línea OPEX
                    opt Si id_contrato_padre == 1 (Contrato Marco TDP)
                        Core->>ModelPI: 24. getIdProductoByCuenta(cuenta)
                        ModelPI->>DB: 25. SELECT id_producto FROM cuenta_x_producto WHERE cuenta = ?
                        DB-->>ModelPI: 26. Retorna idProducto derivado
                        Core->>Core: 27. Asigna id_producto al hijo
                    end
                end
                Core->>DB: 28. UPDATE planobra (hijo) a EN OBRA con OC y Cesta de la bolsa
                Core->>DB: 29. INSERT solicitud_orden_compra (hijo) estado 2 (ATENDIDO)
                Core->>DB: 30. INSERT itemplan_x_solicitud_oc (relación)
            end
        end
    end

    Core->>DB: 31. trans_commit()
    Core-->>UI: 32. Retorna JSON { error: 0, msj: "Todos los registros fueron procesados correctamente" }
    UI->>UI: 33. Notificación de éxito y reseteo del formulario
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Estructura de las Plantillas de Entrada Excel según `tipoSol`
| Modalidad de Atención (`tipoSol`) | Columna A (Col 0) | Columna B (Col 1) | Columna C (Col 2) | Columna D (Col 3) | Validaciones Específicas por Columna |
|---|---|---|---|---|---|
| **1: Creación Masiva OC** | `CODIGO SOLICITUD` | `CESTA` | `ORDEN COMPRA` | `COSTO SAP` | • Solicitud: Longitud 14, estado `PENDIENTE`, `flg_quiebre = 0`, bolsa en `PDT_OC`.<br>• Cesta y OC: Obligatorias y no vacías.<br>• OC: Unicidad estricta en archivo y no existir previamente en `planobra_bolsa`.<br>• Costo SAP: Numérico, margen 0.05 / tolerancia 1 PEN (`RN-MAS-023`). |
| **2: Edición Masiva OC** | `CODIGO SOLICITUD` | *(No aplica)* | *(No aplica)* | `COSTO SAP` | • Solicitud: Longitud 14, estado `PENDIENTE`, `flg_quiebre = 0`, bolsa en `PDT_EDICION`.<br>• Hereda Cesta y OC vigentes de la bolsa.<br>• Costo SAP: Numérico, conciliado con variación. |
| **4: Anulación Masiva OC** | `CODIGO SOLICITUD` | *(No aplica)* | *(No aplica)* | *(No aplica)* | • Solicitud: Longitud 14, estado `PENDIENTE`, `flg_quiebre = 0`, bolsa en `CANCELADO`.<br>• Remueve número de OC asignado (`orden_compra = null`). |

### 3.2 Controles de la Interfaz Web (`v_atencion_solicitud_oc_bolsa`)
| Control UI | Identificador DOM / Name | Tipo Funcional | Comportamiento y Validación |
|---|---|---|---|
| **Selector de Archivo** | `#file` (input file) | Input Archivo | Admite extensiones `.xls`, `.xlsx`. Obligatorio para disparar el procesamiento. |
| **Botón Procesar Archivo** | `#btnProcesar` | Botón Acción | Valida que exista archivo seleccionado y dispara `POST procesarFile` pasando `tipoSolicitud`. Despliega spinner de carga. |
| **Grilla de Previsualización** | `#tabla_total` | DataTable | Muestra las filas procesadas del archivo: Código Solicitud, Itemplan Grupal, Cesta, Orden Compra, Costo Solicitud, Costo SAP y Observación de Validación en color rojo si hay error. |
| **Resumen de Validación** | `#titulo_carga` | Badge / Texto | Indica la cantidad de registros aptos vs total leído: `Se muestran la cantidad registros a cargar (X de Y)`. |
| **Botón Atender Masivo** | `#btnSubirData` | Botón Primario | **Habilitado únicamente si existen registros válidos (`ctnVal > 0`).** Dispara `POST atenderMasivo` enviando el payload JSON de registros válidos bajo transacción atómica. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Mensaje Literal en Pantalla / Backend | Área Responsable | Comportamiento del Sistema |
|---|---|---|---|---|
| Sesión de usuario no detectada | `MSG-MAS-OCG-001` | "Su sesión ha expirado, ingrese nuevamente." | SEGURIDAD / RBAC | Bloqueo de petición y redirección a login |
| Omisión de parámetro tipoSol | `MSG-MAS-OCG-014` | "No se encontró el topo de solicitud." *(literal legacy)* | GESTIÓN GETEC | Rechazo inmediato de la petición AJAX |
| Parámetro tipoSol inválido | `MSG-MAS-OCG-004` | "Tipo de Solicitud inválido." | GESTIÓN GETEC | Rechazo inmediato de la petición AJAX |
| Intento de procesar sin adjunto | `MSG-MAS-OCG-015` | "Debe seleccionar un archivo para procesar data." | GESTIÓN GETEC | Alerta en cliente previa a la subida |
| Archivo con formato distinto a Excel | `MSG-MAS-OCG-016` | "Sólo puede subir archivos de tipo excel (.xls , .xlsx)." | GESTIÓN GETEC | Rechazo por validación MIME |
| Código de solicitud con formato incorrecto | `MSG-MAS-OCG-017` | "CÓDIGO DE SOLICITUD INVÁLIDO." | GESTIÓN GETEC | Marca observación en fila (exige 14 caracteres) |
| Solicitud no existente en BD | `MSG-MAS-OCG-018` | "NO SE ENCONTRÓ UNA SOLICITUD VÁLIDA." | GESTIÓN GETEC | Marca observación en fila y desestima carga |
| Solicitud en estado distinto a PENDIENTE | `MSG-MAS-OCG-019` | "LA SOLICITUD NO ESTA PENDIENTE." | GESTIÓN GETEC | Marca observación en fila (exige estado 1) |
| Itemplan Grupal retenido en quiebre | `MSG-MAS-OCG-020` | "ITEMPLAN GRUPAL EN QUIEBRE." | GESTIÓN GETEC | Marca observación en fila (`flg_quiebre = 1`) |
| Estado de Itemplan no coherente con tipo | `MSG-MAS-OCG-021` | "ESTADO DE ITEMPLAN GRUPAL INVÁLIDO." | GESTIÓN GETEC | Valida `validarEstadoPorTipo` (PDT_OC, PDT_EDICION, CANCELADO) |
| Cesta o número de OC omitidos (Tipo 1) | `MSG-MAS-OCG-022` | "CESTA OBLIGATORIA." / "ORDEN DE COMPRA OBLIGATORIA." | GESTIÓN GETEC | Marca observación en fila en creación de OC |
| Número de OC duplicado en el mismo archivo | `MSG-MAS-OCG-023` | "ORDEN COMPRA REPETIDA EN ARCHIVO." | GESTIÓN GETEC | Bloquea duplicidad intra-archivo |
| Número de OC ya asignado en base de datos | `MSG-MAS-OCG-024` | "ORDEN COMPRA YA EXISTE EN UN ITEMPLAN GRUPAL." | GESTIÓN GETEC | Control de unicidad global de compra (`RN-MAS-024`) |
| Costo SAP no numérico o fuera de tolerancia | `MSG-MAS-OCG-025` | "COSTO SAP INVÁLIDO." / "COSTO SAP FUERA DE MARGEN." | GESTIÓN GETEC | Control de tolerancia 0.05 / 1 PEN (`RN-MAS-023`) |
| Fallo en derivación de producto OPEX | `MSG-MAS-OCG-026` | "No se encontró el id producto asociado a la cuenta." | GESTIÓN GETEC | Rechazo transaccional si contrato marco es TDP y cuenta no mapea |
| Procesamiento masivo conforme | `MSG-MAS-OCG-027` | "Todos los registros fueron procesados correctamente" | GESTIÓN GETEC | Commit exitoso y notificación SweetAlert |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** En el procesamiento batch, las obras hijas vinculadas a bolsas CAPEX reciben su elemento PEP 2; las obras vinculadas a bolsas OPEX reciben la combinatoria CECO, Cuenta, Área Funcional y Línea OPEX, derivando el producto contable desde `cuenta_x_producto` cuando el contrato marco corresponde a TDP (`id_contrato_padre = 1`).
* **`RN-MAS-011` (Asociación Jerárquica Condicional a Itemplan Grupal / OC Grupal):** Todas las obras hijas imputadas en el batch deben pertenecer unívocamente a la bolsa grupal atendida.
* **`RN-MAS-013` (Agrupación y Reglas de Presupuesto en OC Bolsa Móvil):** La OC emitida por SAP ampara bajo un solo techo de compra el total consolidado de las obras hijas.
* **`RN-MAS-021` (Fast-Track y Asignación Directa de OC Bolsa / Itemplan Hijo en Aprobación de Cotización):** Regla medular del flujo. Al confirmarse la atención de Creación de la bolsa (`tipoSol = 1`), todas las obras hijas en estado `EN APROBACIÓN` heredan de forma inmediata la Cesta y Orden de Compra de la bolsa, promoviéndose automáticamente al estado **`EN OBRA`** (`idEstadoPlan = 3`) sin requerir solicitudes unitarias ni esperas adicionales.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal, Costo Mínimo y Vigencia de Contrato Marco):** La bolsa no puede ser liquidada si el contrato marco asociado está inactivo o vencido.
* **`RN-MAS-023` (Tolerancia de Costos y Exención de Moneda Extranjera en Atención Masiva de OC):** En contratos en moneda nacional (`PEN`), la discrepancia entre el costo web acumulado y el costo liquidado en SAP no debe superar la tolerancia de 1 unidad ($|\text{Costo Web} - \text{Costo SAP}| \le 1.00$ / margen 0.05). En contratos pactados en Dólares (`USD`), la tolerancia se exime automáticamente.
* **`RN-MAS-024` (Unicidad de Orden de Compra y Control de Quiebres Presupuestales en Carga Masiva):** La Orden de Compra ingresada debe ser estrictamente unívoca en el sistema y la solicitud no debe registrar quiebres activos (`flg_quiebre = 0`).
* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Las mutaciones del contenedor y de los hijos respetan la máquina de estados canónica, generando auditoría inmutable en `log_solicitud_oc_bolsa`, `log_planobra_bolsa` y `log_planobra_bolsa_auditoria`.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Operación reservada exclusivamente para analistas financieros de GETEC con permisos de atención masiva.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Carga, Parseo y Validación Estructural del Archivo Excel de Atención
* **Propósito Operativo:** Permitir al analista de GETEC cargar el archivo de liquidación de SAP y realizar el pre-análisis sintáctico y estructural en lote.
* **Criterios de Entrada:** Archivo binario Excel (`.xls`, `.xlsx`), `tipoSolicitud` (`1: Creación`, `2: Edición`, `4: Anulación`).
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar sesión activa y correspondencia del parámetro `tipoSol` (`MSG-MAS-OCG-001`, `MSG-MAS-OCG-004`).
  * Validar tipo MIME oficial de hojas de cálculo de Microsoft Excel (`MSG-MAS-OCG-016`).
  * Mapear dinámicamente columnas según la modalidad:
    - En Creación (`tipoSol = 1`): Extraer Código Solicitud, Cesta, Orden de Compra y Costo SAP.
    - En Edición (`tipoSol = 2`): Extraer Código Solicitud y Costo SAP (hereda Cesta y OC de la base de datos).
    - En Anulación (`tipoSol = 4`): Extraer Código Solicitud (hereda datos para dar de baja la OC).
  * Sanitizar cadenas eliminando espacios, saltos de línea y tabulaciones (`_removeEnterYTabs`).
* **Resultado y Efecto de Negocio:** Generación de la estructura interna de filas pre-procesadas para su contraste contra la base de datos.
* 📌 *Traza Legacy de Verificación:* `C_atencion_solicitud_oc_bolsa::procesarFile` y `mapRowExcel`.

#### Capacidad 2: Validación Financiera Multicriterio, Margen de Tolerancia y Unicidad de OC
* **Propósito Operativo:** Evaluar en lote la consistencia de cada fila respecto a las reglas de negocio y restricciones presupuestales antes de autorizar la persistencia.
* **Criterios de Entrada:** Arreglo estructurado de filas del Excel.
* **Lógica de Decisión y Reglas de Negocio:**
  * Consultar masivamente las solicitudes coincidentes en `solicitud_oc_bolsa` (`getSolicitudesByCodigos`).
  * Consultar masivamente las órdenes de compra en `planobra_bolsa` (`getOrdenesCompraActivas`).
  * Validar para cada fila:
    1. Longitud exacta de 14 caracteres del código de solicitud (`MSG-MAS-OCG-017`).
    2. Existencia de la solicitud en base de datos (`MSG-MAS-OCG-018`).
    3. Estado obligatorio de la solicitud en `1` (`PENDIENTE`) (`MSG-MAS-OCG-019`).
    4. Ausencia de quiebre presupuestal activo (`flg_quiebre == 0`) (`MSG-MAS-OCG-020`).
    5. Correspondencia de estado del Itemplan según modalidad (`validarEstadoPorTipo`: `PDT_OC`, `PDT_EDICION`, `CANCELADO`) (`MSG-MAS-OCG-021`).
    6. En modalidad 1: Obligatoriedad de Cesta y OC, unicidad intra-archivo y unicidad en base de datos (`RN-MAS-024`, `MSG-MAS-OCG-022`, `023`, `024`).
    7. Control de margen de costos: el Costo SAP debe ser numérico y encontrarse dentro del margen del 5% y tolerancia de 1 PEN respecto al costo cotizado (`RN-MAS-023`, `MSG-MAS-OCG-025`).
* **Resultado y Efecto de Negocio:** Separación transparente entre registros válidos (`arrayValido`) y registros observados (`arrayTb`), desplegando en pantalla el resumen de control.
* 📌 *Traza Legacy de Verificación:* `C_atencion_solicitud_oc_bolsa::getDataExcelProcesado`.

#### Capacidad 3: Liquidación Transaccional Batch de Solicitudes de Bolsa ante SAP
* **Propósito Operativo:** Confirmar la persistencia atómica en base de datos de las órdenes de compra liquidadas en SAP ERP.
* **Criterios de Entrada:** Payload estructurado `arrayDataFile` con los registros válidos.
* **Lógica de Decisión y Reglas de Negocio:**
  * Iniciar transacción de base de datos (`trans_begin`).
  * Por cada registro válido:
     1. Actualizar `solicitud_oc_bolsa` fijando `estado = 2` (`ATENDIDO`), `fecha_atencion = NOW()`, `usuario_atencion_id = idUsuario`, y registrando OC, Cesta y Costo SAP.
     2. Insertar auditoría de cambio en `log_solicitud_oc_bolsa` con `tipo_movimiento = 2` (`ATENCION`).
     3. Actualizar `planobra_bolsa` mutando el estado operativo según modalidad:
        - Tipo 1: Asignar `orden_compra` y transicionar a `ID_ESTADO_PLAN_EN_OBRA` (`idEstadoPlan = 3`).
        - Tipo 2: Transicionar a `4` (`TERMINADO`).
        - Tipo 4: Fijar `orden_compra = null` y registrar auditoría delta en `log_planobra_bolsa_auditoria`.
* **Resultado y Efecto de Negocio:** Solicitudes de bolsa atendidas y contratos regularizados financieramente.
* 📌 *Traza Legacy de Verificación:* `C_atencion_solicitud_oc_bolsa::atenderMasivo`.

#### Capacidad 4: Orquestación Fast-Track y Despacho Automático de Obras Hijas hacia EN OBRA (`RN-MAS-021`)
* **Propósito Operativo:** Desbloquear de forma simultánea y automatizada todas las obras hijas vinculadas a la bolsa que se encuentren cotizadas y aprobadas, eliminando la tramitación burocrática unitaria.
* **Criterios de Entrada:** `itemplan_bolsa` de la solicitud de creación atendida (`tipoSol = 1`).
* **Lógica de Decisión y Reglas de Negocio:**
  * Recuperar mediante `getDetalleIpHijosByIpBolsa` todas las obras hijas en estado `EN APROBACIÓN` (`idEstadoPlan = 2`).
  * Por cada obra hija detectada:
     1. Generar nuevo código correlativo de solicitud hijo (`getNextCodSolicitud()`).
     2. Actualizar el maestro `planobra` del hijo promoviéndolo directamente a `EN OBRA` (`idEstadoPlan = 3`), imputando la Cesta y Orden de Compra de la bolsa, fijando `costo_unitario_mo = monto_mo`, `costo_sap = monto_mo`, `posicion = 1` y `estado_sol_oc = 'ATENDIDO'`.
     3. Insertar registro en `solicitud_orden_compra` en estado `2` (`ATENDIDO`) y crear el vínculo en `itemplan_x_solicitud_oc`.
     4. Imputar la estructura de financiamiento:
        - Si es CAPEX: imputar el elemento `pep2`.
        - Si es OPEX: imputar `ceco`, `cuenta`, `area_funcional` e `idlineaopex`. Si el contrato marco corresponde a TDP (`id_contrato_padre = 1`), invocar `m_planobra_pi::getIdProductoByCuenta` y derivar el producto contable obligatorio desde `cuenta_x_producto`.
* **Resultado y Efecto de Negocio:** Cientos de obras de despliegue habilitadas para el inicio de construcción física en campo en un solo clic.
* 📌 *Traza Legacy de Verificación:* `C_atencion_solicitud_oc_bolsa::procesarHijosBolsa`.

### 6.2 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Carga y Parseo Satisfactorio de Plantilla Excel (Happy Path):**
  * **Dado que** un analista de GETEC accede a `/SolicitudOcBolsa/atencionMasiva?tipoSol=1`,
  * **Cuando** selecciona un archivo Excel válido con 50 registros de solicitudes de creación y pulsa "Procesar Archivo",
  * **Entonces** el sistema valida la estructura, verifica que las solicitudes estén pendientes y sin quiebres, audita la unicidad de OC y despliega la grilla indicando `Se muestran la cantidad registros a cargar (50)`, habilitando el botón "Guardar Data".

* **Escenario 2: Liquidación Transaccional y Disparo de Fast-Track para Obras Hijas (`RN-MAS-021`):**
  * **Dado que** la grilla muestra solicitudes válidas de Creación de OC de bolsa,
  * **Cuando** el analista pulsa "Guardar / Atender Masivo",
  * **Entonces** el sistema ejecuta una transacción atómica, actualiza `solicitud_oc_bolsa` a `ATENDIDO`, transiciona `planobra_bolsa` a `EN OBRA`, y promueve automáticamente todas las obras hijas en aprobación directamente hacia el estado `EN OBRA` con la OC y Cesta de la bolsa, mostrando `"Todos los registros fueron procesados correctamente"`.

* **Escenario 3: Rechazo de Fila por Duplicidad de Orden de Compra en Base de Datos (`RN-MAS-024`):**
  * **Dado que** el archivo Excel contiene un número de Orden de Compra que ya se encuentra asignado a otra bolsa en `planobra_bolsa`,
  * **Cuando** se ejecuta `procesarFile`,
  * **Entonces** el sistema marca dicha fila en rojo con el comentario `"ORDEN COMPRA YA EXISTE EN UN ITEMPLAN GRUPAL."` (`MSG-MAS-OCG-024`), excluyendo ese registro de la lista válida para evitar colisiones presupuestales.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidades 1 y 2: Carga, Parseo y Pre-validación Multicriterio** | `HU-MAS-085` | Consola y Pre-validación Multicriterio de Carga Batch de Solicitudes OC Grupal vía Excel | `certificacion_compras` | Ingesta Multipart / Pre-validación Batch | `04_borradores/HU-MAS-085/` (`Draft`) |
| **Capacidad 3: Liquidación Transaccional Batch de Solicitudes de Bolsa** | `HU-MAS-086` | Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP | `certificacion_compras` | Backend Transaccional Batch / Conciliación | `04_borradores/HU-MAS-086/` (`Draft`) |
| **Capacidad 4: Orquestación Fast-Track y Despacho de Obras Hijas (RN-MAS-021)** | `HU-MAS-087` | Motor de Herencia Presupuestal y Despacho Automático Fast-Track de Obras Hijas (`RN-MAS-021`) | `certificacion_compras` | Orquestación de Negocio / Fast-Track / Integración | `04_borradores/HU-MAS-087/` (`Draft`) |

