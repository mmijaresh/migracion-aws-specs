---
version: "1.0.0"
status: "IN_REVIEW"
domain: "fija"
subdomain: "despliegue_fija"
flow_type: "extractor"
route: "/generar_excelItemMadreCerti"
legacy_trace:
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelItemMadreCerti"
  model: "models/mf_extractor/M_extractor.php"
jira_metadata:
  epic_key: "HL-133"
  parent_story: "HU-FIJ-067"
  child_stories:
    - "HU-FIJ-067"
related_terms:
  - "ITEMPLAN MADRE"
  - "ITEMPLAN HIJO"
  - "CERTIFICACION"
  - "ORDEN DE COMPRA"
---

# Flujo de Proceso - Extractor CSV Itemplan Madre Certificado (`/generar_excelItemMadreCerti`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_ITEMPLAN_MADRE_CERTIFICADO`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generar_excelItemMadreCerti`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getItemplanMadreCertificado`)  
> **Ruta Canónica:** `/generar_excelItemMadreCerti` | **Permiso DB Vinculado:** Extractor (`extrac` [Permiso DB: 28])  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-067` (Consola de Extracción, Filtros Multicriterio y Exportación Masiva de Métricas de Obra)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza el proceso operacional de extracción masiva y descarga continua en streaming del reporte consolidado de obras bajo esquema Itemplan Madre debidamente certificadas en proyectos de Crecimiento Vertical y Red Fija, denominado `ItemplanMadre_cv_certi.csv`.

El servicio integra la vinculación jerárquica entre la obra matriz (`itemplan_madre`) y sus planes de obra derivados o hijos (`planobra`), consolidando las órdenes de trabajo y propuestas de obra aprobadas (`planobra_po`), los subproyectos asignados (`subproyecto`), la empresa colaboradora contratista responsable de la ejecución (`empresacolab`), las solicitudes de certificación de orden de compra asociadas (`itemplan_madre_solicitud_orden_compra`) y los estados operativos oficiales en el ciclo de vida (`estadoplan`). De forma complementaria, audita la traza de descarga en el log de seguimiento institucional (`logTrack`), garantizando visibilidad transversal de las órdenes certificadas, montos devengados y códigos formales de certificación emitidos ante el cliente institucional.

### 1.2 Matriz RACI
La gobernanza del proceso de extracción del reporte Itemplan Madre Certificado involucra los siguientes roles organizacionales y responsabilidades operativas:

| Actividad Operativa / Fase | Gestor de Obra | Jefe de Obra EECC | Validador PQT | Gestor VR | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Invocación de Extracción de Itemplan Madre Certificado** | **A / R** | C | I | I | **S** |
| **2. Verificación de Permisos y Control de Sesión RBAC** | I | I | I | I | **A / R** |
| **3. Extracción Jerárquica Madre-Hijo y Cruce de Certificación** | I | I | I | I | **A / R** |
| **4. Generación de Stream y Descarga de Archivo CSV** | **A / R** | I | I | I | **A / R** |
| **5. Auditoría de Trazabilidad en Bitácora y Registro de Log** | I | I | I | I | **A / R** |

* **R (Responsible):** Gestor de Obra ejecuta la extracción y analiza el estado de certificación de las obras; el Sistema Orquestador procesa la consulta y genera el flujo de datos continuo.
* **A (Accountable):** Gestor de Obra responde por la consistencia de los datos reportados y las conciliaciones financieras derivadas de la certificación de órdenes de compra.
* **S (Support):** Sistema Orquestador HubLean provee el motor transaccional de consulta y entrega de datos; Jefe de Obra EECC suministra sustentos técnicos ante observaciones de liquidación en campo.
* **C (Consulted):** Validador PQT ante discrepancias en partidas o costos de órdenes de trabajo asociadas a la obra.
* **I (Informed):** Gestor VR y roles analíticos reciben copia informativa de los indicadores de certificación y liquidación de obra.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Criterios de Elegibilidad
Para que una obra madre y sus planes derivados sean extraídos en el reporte consolidado de certificación, el registro maestro debe satisfacer copulativamente las siguientes condiciones funcionales:

1. **Sesión Autenticada y Rol Autorizado:** El operador debe contar con una sesión activa en la plataforma HubLean / PlanObra 2.0 y tener asignado un rol con autorización sobre el módulo de Extractor de Reportes (`extrac` [Permiso DB: 28]), bajo el cumplimiento de las políticas de control de acceso (`RN-GLO-001`, `RN-GLO-002`).
2. **Existencia de Vínculo Jerárquico Madre-Hijo:** La obra secundaria (`planobra.itemplan`) debe encontrarse formalmente enlazada al Itemplan Madre mediante el campo identificador `po.itemPlanPE = i.itemplan_m`, cumpliendo con la estructura estándar de nomenclatura alfanumérica (`RN-FIJ-001`).
3. **Solicitud de Certificación de Orden de Compra Aprobada:** La obra madre debe contar con una solicitud de certificación de orden de compra en estado Aprobado [Estado 2] (`ss.estado = 2`), correspondiente a tipo de solicitud Certificación [Tipo 3] (`ss.tipo_solicitud = 3`), vinculada mediante el código unívoco `ss.codigo_solicitud = i.solicitud_oc_certi`.
4. **Asignación de Estación de Trabajo en Orden de Pedido:** La orden de pedido asociada (`planobra_po`) debe corresponder a la estación técnica de Diseño [Estación 1] (`ppo.idEstacion = 1`) para la determinación del costo de mano de obra aprobado.
5. **Rango Temporal de Certificación Vigente:** La fecha de certificación registrada en el plan de obra (`po.fecha_certifica`) debe encontrarse comprendida entre el 1 de enero de 2024 y la fecha actual de consulta (`BETWEEN DATE('2024-01-01') AND DATE(NOW())`).

### 2.2 Catálogo Maestro de Estados de Plan de Obra Involucrados
El proceso de extracción abarca las obras madres e hijas en sus distintos estados de avance en el ciclo de vida:

| Código Estado | Nombre del Estado Operativo | Descripción y Alcance de Negocio |
|:---:|:---|:---|
| `1` | `Pre Diseño` | Registro preliminar del Itemplan previo a asignación técnica de ingeniería. |
| `2` | `Diseño` | Etapa de formulación de planos, replanteo y dimensionamiento de red. |
| `3` | `En Obra` | Ejecución física de obra civil, canalizaciones y tendido de cableado en campo. |
| `4` | `Terminado` | Conclusión de actividades operativas por parte de la contrata ejecutora. |
| `5` | `Cerrado` | Liquidación contable, financiera y administrativa total de la obra. |
| `6` | `Cancelado` | Obra anulada sin devengo de costos ni continuidad técnica. |
| `7` | `Diseño Ejecutado` | Aprobación de expediente técnico de ingeniería de red. |
| `8` | `Pre Registro` | Registro preliminar de obra en fase de viabilidad técnica y validación. |
| `9` | `Pre Liquidado` | Obras con verificación técnica aprobada pendientes de acta y pago. |
| `10` | `Trunco` | Obras paralizadas o suspendidas por factores externos o municipales. |
| `11` | `Diseño Parcial` | Formulación parcial de entregables de diseño técnico. |
| `12` | `En Aprobación` | Obras pendientes de validación técnica y conformidad presupuestal. |
| `22` | `En Certificación` | Emisión y circuito de firma de actas de liquidación técnica. |
| `23` | `Certificado` | Certificación final emitida y remitida para liquidación de orden de compra. |

### 2.3 Catálogo Maestro de Estaciones Técnicas de Red Fija (28 Estaciones)
Las órdenes de trabajo y propuestas técnicas asociadas a los proyectos de infraestructura de Red Fija se estructuran a través del catálogo maestro de 28 estaciones técnicas:

| ID Estación | Estación Técnica | Alcance y Especialidad Operativa |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería de planta externa, rutas de fibra, dimensionamiento y planimetría. |
| 02 | `COAXIAL` | Tendido, conectorización y acondicionamiento de red de cable coaxial. |
| 03 | `OC COAXIAL` | Obra civil para tendido de infraestructura coaxial y canalizaciones. |
| 04 | `FUENTE` | Instalación y configuración de fuentes de alimentación de red HFC. |
| 05 | `FO` | Tendido, fusionado y empalmes de fibra óptica de acceso y transporte. |
| 06 | `OC FO` | Obra civil asociada a canalización, zanjado y cámaras para fibra óptica. |
| 07 | `ENERGIA` | Sistemas de energía, bancos de baterías y tableros eléctricos. |
| 08 | `MULTIPAR` | Red de cableado multipar de cobre tradicional. |
| 09 | `INST. TROBA` | Instalación de equipos activos receptores ópticos (Trobas HFC). |
| 10 | `INTEGRACION TROBA` | Ajuste de niveles RF, calibración de señal e integración con cabecera. |
| 11 | `PIN` | Instalaciones y tendidos en Planta Interna (centrales y nodos). |
| 12 | `PART. OPTICA` | Partición y división óptica en derivadores y cajas de distribución. |
| 13 | `UM` | Trabajos en última milla para altas y acometidas de clientes. |
| 14 | `AT. CLIENTE` | Adecuaciones específicas de infraestructura en sedes corporativas. |
| 15 | `FO_ALIM` | Tendido de cables de fibra óptica para rutas de alimentación principal. |
| 16 | `FO_DIST` | Redes de distribución óptica hacia cajas terminales CTO y FAT. |
| 17 | `ODF` | Bastidores de distribución de fibra óptica y ordenamiento de jumpers. |
| 18 | `RETIRO_CABLE` | Desmontaje y recuperación de cables obsoletos en desuso. |
| 19 | `RUTA FO` | Canalizaciones y tendidos de enlaces troncales de larga distancia. |
| 20 | `LICENCIA` | Gestión administrativa de permisos de vía pública ante municipios. |
| 21 | `ADICIONALES_EXTRA` | Trabajos excepcionales no contemplados en el alcance inicial. |
| 22 | `MANTENIMIENTO` | Reparaciones correctivas y preventivas de planta de acceso. |
| 23 | `RUTA COAX` | Infraestructura de transporte y enlaces coaxiales de distribución. |
| 24 | `TRANSPORTE` | Nodos de red dorsal y equipamiento de alta capacidad. |
| 25 | `POSTE` | Plantado, aplomado, retensado y rotulado de postes de soporte aéreo. |
| 26 | `INFRAESTRUCTURA` | Obras civiles mayores, canalizaciones de ductos y cámaras de paso. |
| 27 | `SIN TAPA` | Regularización y reposición de cámaras de registro sin protección. |
| 28 | `TAPA DAÑADA` | Sustitución de tapas deterioradas o con riesgo de hundimiento. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa y Streaming CSV (Única Modalidad Operativa)
La operativa de extracción del reporte Itemplan Madre Certificado se ejecuta como un proceso atómico de generación en streaming hacia el cliente:

1. **Paso 1 (Invocación del Extractor de Itemplan Madre Certificado):** El usuario gestor de obra selecciona la opción de exportación del reporte de Itemplan Madre Certificado desde la consola general de reportes o enlace parametrizado, ejecutando la solicitud hacia `/generar_excelItemMadreCerti`.
2. **Paso 2 (Validación de Seguridad y Autenticación):** El orquestador backend verifica la sesión activa del usuario y los privilegios de acceso para la descarga de reportes operativos de obra (`RN-GLO-001`, `RN-GLO-002`).
3. **Paso 3 (Preparación del Stream de Descarga Binaria):**
   - El controlador inicializa la respuesta HTTP configurando las cabeceras binarias `Content-Type: application/octet-stream` y `Content-Transfer-Encoding: Binary`.
   - Se fija la cabecera de disposición de archivo adjunto con nombre predeterminado: `Content-Disposition: attachment; filename="ItemplanMadre_cv_certi.csv"`.
   - Se abre el buffer de salida directo de memoria `php://output` en modo de escritura (`'w'`).
4. **Paso 4 (Consulta Jerárquica y Consolidación de Datos):**
   - El sistema invoca al modelo de extracción ejecutando el método consolidado `getItemplanMadreCertificado()`.
   - La consulta integra transaccionalmente el plan de obra derivado (`planobra`), la obra matriz (`itemplan_madre`), las órdenes de compra de mano de obra (`planobra_po`), los subproyectos asociados (`subproyecto`), la empresa colaboradora ejecutora (`empresacolab`), las solicitudes de certificación de orden de compra aprobadas (`itemplan_madre_solicitud_orden_compra`) y las descripciones de estado operativo (`estadoplan`).
   - Se aplican los filtros de consistencia para órdenes en estación Diseño [Estación 1], solicitudes de certificación tipo 3 en estado aprobado 2, y fechas de certificación desde el año 2024.
5. **Paso 5 (Escritura de Cabecera y Formateo de Registros):**
   - Si la consulta retorna registros (`count > 0`), se escribe en el buffer la cabecera oficial de 11 columnas delimitada por tabulaciones (`\t`):
     `ITEMPLAN MADRE \t ITEMPLAN HIJO \t COD PO \t COSTO PO \t ESTADO MADRE \t ESTADO HIJO \t SUBPROYECTO \t ORDEN DE COMPRA \t # CERT. \t MONTO CERTI. \t EECC`
   - Por cada fila del resultado, se sanitiza la cadena mediante decodificación de caracteres para garantizar la correcta representación de tildes y caracteres especiales, escribiendo de forma secuencial las tuplas al stream de salida.
6. **Paso 6 (Registro en Bitácora y Finalización):**
   - Se cierra el buffer de salida de datos mediante `fclose()`.
   - El orquestador ejecuta el registro de auditoría en la bitácora institucional mediante el módulo de seguimiento (`logTrack('EXTRACTOR/ITEMPLAN MADRE CERTI.')`), registrando la ruta, el usuario y la marca temporal de la descarga.
   - El navegador del usuario completa la recepción del archivo `ItemplanMadre_cv_certi.csv`.
   - En caso de ocurrir una excepción inesperada durante la generación, el orquestador captura el error retornando la notificación de falla interna correspondiente.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgrafo_Autenticacion [" FASE 1: Verificación de Sesión y Permisos "]
        A["🟢 Inicio: Solicitud de Extracción Itemplan Madre Certificado (/generar_excelItemMadreCerti)"] --> B["Verificar Credenciales de Sesión y Permisos de Extracción"]
        B --> C{"¿Usuario Autenticado y con Permiso Válido?"}
        C -- "No" --> ERR_AUTH["🔴 Denegar Acceso y Redirigir a Inicio de Sesión"]
    end

    subgraph Subgrafo_Preparacion [" FASE 2: Preparación del Canal de Descarga "]
        C -- "Sí" --> D["Configurar Cabeceras HTTP para Descarga Binaria"]
        D --> E["Abrir Descriptor de Salida de Memoria para Transmisión Continua"]
    end

    subgraph Subgrafo_Extraccion [" FASE 3: Consulta de Obras Certificadas y Jerarquía Madre-Hijo "]
        E --> F["Consultar Jerarquía Madre-Hijo con Órdenes Aprobadas y Solicitudes de Certificación"]
        F --> G{"¿Existen Registros para la Extracción?"}
        G -- "No" --> WARN_EMPTY["Emitir Archivo Vacío y Registrar Traza"]
        WARN_EMPTY --> END_EMPTY["🔴 Conclusión sin Registros"]
    end

    subgraph Subgrafo_Streaming [" FASE 4: Escritura Tabulada, Trazabilidad y Descarga "]
        G -- "Sí" --> H["Escribir Cabecera Canónica de 11 Columnas Delimitada por Tabulación"]
        H --> I["Iterar Conjunto de Registros y Aplicar Normalización de Caracteres"]
        I --> J["Transmitir Tuplas al Stream de Descarga hacia la Consola del Usuario"]
        J --> K["Cerrar Descriptor de Salida y Registrar Auditoría de Operación"]
        K --> END_OK["🟢 Descarga Exitosa de ItemplanMadre_cv_certi.csv"]
    end
```

### 4.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra
    participant Front as Consola Web HubLean
    participant Ctrl as Controlador de Extracción
    participant Repo as Repositorio de Datos de Obra
    participant Track as Bitácora de Trazabilidad

    Gestor->>Front: 1. Solicita descarga de reporte Itemplan Madre Certificado
    Front->>Ctrl: 2. Petición de generación y descarga (/generar_excelItemMadreCerti)
    Ctrl->>Ctrl: 3. Valida sesión de usuario y privilegios de extracción
    Ctrl->>Ctrl: 4. Inicializa cabeceras HTTP de adjunto (ItemplanMadre_cv_certi.csv)
    Ctrl->>Ctrl: 5. Abre descriptor de salida de transmisión continua
    Ctrl->>Repo: 6. Consulta obras madre-hijo con órdenes y solicitudes de certificación
    Repo-->>Ctrl: 7. Retorna conjunto de datos de obras certificadas
    alt Existen Registros de Obras Certificadas
        Ctrl->>Front: 8. Escribe fila de cabecera con delimitadores de tabulación
        loop Por cada registro obtenido
            Ctrl->>Front: 9. Transmite tupla formateada al flujo de descarga
        end
        Ctrl->>Ctrl: 10. Cierra descriptor de salida de datos
        Ctrl->>Track: 11. Registra evento de extracción en bitácora (EXTRACTOR/ITEMPLAN MADRE CERTI.)
        Front-->>Gestor: 12. Completa guardado local de ItemplanMadre_cv_certi.csv
    else Sin Registros Disponibles
        Ctrl->>Ctrl: 13. Cierra descriptor sin contenido de datos
        Ctrl->>Track: 14. Registra evento de auditoría en bitácora
        Front-->>Gestor: 15. Descarga de archivo sin filas de detalle
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de la Invocación HTTP
El endpoint `/generar_excelItemMadreCerti` opera como un servicio de extracción consolidada que genera la descarga directa del archivo sin requerir parámetros de formulario obligatorios en la URL:

| Parámetro / Componente | Tipo de Parámetro | Método HTTP | Obligatoriedad | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| `Ruta /generar_excelItemMadreCerti` | Endpoint URL | `GET / POST` | Obligatorio | Invoca la generación directa del archivo consolidado `ItemplanMadre_cv_certi.csv`. |
| `Sesión de Usuario` | Cookie de Sesión / JWT | Cabecera HTTP | Obligatorio | Valida que el usuario tenga privilegios operativos para emitir extractores de datos (`RN-GLO-002`). |

### 5.2 Estructura y Especificación de Columnas del Archivo CSV Generado
El archivo `ItemplanMadre_cv_certi.csv` contiene exactamente las 11 columnas oficiales emitidas por el método del controlador en la línea de salida de datos:

| N° | Columna en Archivo CSV | Campo Origen en Base de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN MADRE` | `i.itemplan_m` | Alfanumérico (13) | Código de la obra matriz que agrupa los proyectos derivados (`RN-FIJ-001`). |
| 02 | `ITEMPLAN HIJO` | `po.itemplan` | Alfanumérico (13) | Código unívoco del plan de obra secundario ejecutado en campo. |
| 03 | `COD PO` | `ppo.codigo_po` | Alfanumérico (25) | Identificador formal de la orden de pedido asociada a la estación técnica. |
| 04 | `COSTO PO` | `ppo.costo_total` | Numérico Decimal (12,2) | Valor total presupuestado de la orden de pedido en soles. |
| 05 | `ESTADO MADRE` | `ei.estadoPlanDesc` | Texto (50) | Estado administrativo actual de la obra madre en el ciclo de vida. |
| 06 | `ESTADO HIJO` | `e.estadoPlanDesc` | Texto (50) | Estado administrativo actual del plan de obra hijo. |
| 07 | `SUBPROYECTO` | `s.subProyectoDesc` | Texto (150) | Denominación del subproyecto de telecomunicaciones asociado a la obra. |
| 08 | `ORDEN DE COMPRA` | `ss.orden_compra` | Alfanumérico (20) | Número oficial de la orden de compra emitida por el sistema financiero. |
| 09 | `# CERT.` | `ss.codigo_certificacion` | Alfanumérico (30) | Código de identificación de la certificación de orden de compra atendida. |
| 10 | `MONTO CERTI.` | `i.costo_unitario_mo_certi` | Numérico Decimal (12,2) | Monto unitario de mano de obra formalmente certificado en la liquidación. |
| 11 | `EECC` | `ee.empresaColabDesc` | Texto (100) | Razón social de la Empresa Colaboradora contratista responsable. |

### 5.3 Atributos Complementarios del Modelo de Datos
La consulta de extracción evalúa condiciones adicionales de trazabilidad e indicadores de obra:

| Atributo Relacional | Origen de Datos | Tipo de Dato | Utilidad Operativa y de Auditoría |
|---|---|---|---|
| `tipo_solicitud` | `itemplan_madre_solicitud_orden_compra.tipo_solicitud` | Numérico Entero | Valida que la solicitud corresponda a certificación [Tipo 3]. |
| `solicitud_oc_certi` | `itemplan_madre.solicitud_oc_certi` | Alfanumérico | Enlace foráneo hacia el código de solicitud de certificación aprobada. |
| `estado` | `itemplan_madre_solicitud_orden_compra.estado` | Numérico Entero | Valida que la solicitud se encuentre en estado Aprobado [Estado 2]. |
| `fecha_certifica` | `planobra.fecha_certifica` | Fecha / Timestamp | Marca temporal de la certificación de obra empleada como criterio de corte temporal. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida o expirada | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Redirección a la pantalla de autenticación de usuarios | "Su sesión ha expirado o no cuenta con autorización para acceder al extractor." |
| Privilegios insuficientes para extracción de datos | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Bloqueo de acceso al recurso y registro de evento en bitácora | "No dispone de los permisos requeridos para generar reportes de Itemplan Madre Certificado." |
| Falla interna durante la generación del archivo | `MSG-FIJ-003` | `INTERNAL_ERROR` | Soporte y Sistemas | Captura de excepción y emisión de estado de error | "Error interno, al crear archivo" |
| Falla de comunicación con el repositorio de datos | `MSG-FIJ-004` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la descarga y emisión de estado de error | "Error interno al procesar el reporte de Itemplan Madre Certificado. Reintente en unos minutos." |
| No se encontraron registros de obras certificadas para exportar | `MSG-FIJ-005` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de archivo con cabecera sin filas de datos | "No existen registros de Itemplan Madre Certificado disponibles para el periodo de corte." |
| Interrupción prematura del flujo de transmisión | `MSG-FIJ-006` | `STREAM_ABORTED` | Redes y Comunicaciones | Cierre forzoso de descriptor y registro de advertencia en logs | "La conexión se interrumpió durante la descarga del archivo. Vuelva a iniciar la operación." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

### 7.1 Reglas Globales de Seguridad y Control de Sesión
- **`RN-GLO-001` (Control de Autenticación y Sesión de Usuario):** Toda solicitud dirigida a rutas de extracción de datos requiere que el usuario cuente con una sesión autenticada activa en el sistema. Solicitudes anónimas son rechazadas de inmediato.
- **`RN-GLO-002` (Autorización Basada en Perfiles y Permisos RBAC):** El acceso al método de extracción `/generar_excelItemMadreCerti` está supeditado a que el perfil del usuario tenga asignado el permiso de Extractor de Datos (`extrac` [Permiso DB: 28]). Si el perfil no cuenta con esta autorización, el sistema deniega el acceso.

### 7.2 Reglas de Dominio de Red Fija
- **`RN-FIJ-001` (Estructura y Validación de Nomenclatura del Itemplan):** Los códigos de Itemplan Madre e Itemplan Hijo deben cumplir rigurosamente con la estructura estándar de 13 caracteres alfanuméricos (`XX-YY-ZZZZZZZ`), identificando unívocamente cada iniciativa en el ecosistema de Red Fija.
- **`RN-FIJ-004` (Consistencia y Validación de Estados Operativos de Obra):** La extracción de obras bajo esquema Itemplan Madre evalúa la vigencia de las solicitudes de certificación de orden de compra asociadas, requiriendo que la solicitud se encuentre en estado Aprobado [Estado 2] y que la fecha de certificación se encuentre en el periodo oficial de vigencia operativa.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción Masiva y Streaming de Itemplan Madre Certificado (HU-FIJ-067)
* **Propósito Operativo:** Proveer a los gestores de obra, analistas financieros y auditores una herramienta de extracción masiva y de alto desempeño para descargar en streaming el consolidado de obras matrices e hijas formalmente certificadas, permitiendo conciliar órdenes de compra, códigos de certificación y costos de mano de obra devengados.
* **Criterios de Entrada:** Invocación del servicio `/generar_excelItemMadreCerti` por parte de un usuario con sesión activa y permisos habilitados de extracción de datos de Red Fija.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa del operador (`RN-GLO-001`, `RN-GLO-002`).
  - Consultar en el repositorio maestro las obras hijas asociadas a su respectiva obra matriz (`po.itemPlanPE = i.itemplan_m`).
  - Validar que exista una solicitud de orden de compra de certificación [Tipo 3] en estado Aprobado [Estado 2] vinculada al Itemplan Madre (`RN-FIJ-004`).
  - Filtrar las órdenes de compra asignadas a la estación técnica de Diseño [Estación 1] con fecha de certificación comprendida entre el año 2024 y la fecha actual.
  - Generar el descriptor binario de salida con nombre de archivo `ItemplanMadre_cv_certi.csv`.
  - Escribir la cabecera canónica de 11 columnas con delimitador de tabulación e iterar las tuplas de obras aplicando normalización de caracteres.
  - Registrar la traza de auditoría en la bitácora institucional mediante `logTrack('EXTRACTOR/ITEMPLAN MADRE CERTI.')`.
  - Concluir la transmisión y liberar el buffer de memoria.
* **Resultado y Efecto de Negocio:** Entrega exitosa en el equipo del usuario del archivo `ItemplanMadre_cv_certi.csv` con los datos normalizados de Itemplan Madre, Itemplan Hijo, orden de pedido, costo de orden, estados operativos, subproyecto, orden de compra, código de certificación, monto certificado y contratista ejecutora.
* 📌 *Traza Legacy de Verificación:* Método `generar_excelItemMadreCerti()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getItemplanMadreCertificado()` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Conciliación Financiera y Contable:** Los montos de certificación extraídos son insumo esencial para el área de control financiero y auditoría presupuestal en la validación de desembolsos hacia las empresas colaboradoras.
- **Liquidación de Órdenes de Compra en Sistemas ERP:** Facilita la correlación entre las órdenes de compra emitidas en sistemas externos y los códigos de certificación registrados en la plataforma técnica.
- **Trazabilidad de Proyectos de Crecimiento Vertical:** Conecta las obras matrices con el avance específico de los planes derivados ejecutados en edificios y condominios residenciales.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa del Reporte de Itemplan Madre Certificado (Happy Path)
- **Dado que** un Gestor de Obra cuenta con sesión activa y permiso de Extractor de Datos habilitado,
- **Cuando** invoca la ruta de extracción `/generar_excelItemMadreCerti`,
- **Entonces** el sistema configura las cabeceras HTTP binarias para la descarga de `ItemplanMadre_cv_certi.csv`,
- **Y** consulta las obras certificadas vinculadas a iniciativas madre en el repositorio de datos,
- **Y** escribe la cabecera canónica de 11 columnas delimitada por tabulaciones,
- **Y** transmite las tuplas formateadas al stream de descarga del navegador,
- **Y** registra el evento en la bitácora de auditoría institucional (`logTrack`), completando la descarga con estado exitoso.

#### Escenario 2: Intento de Acceso sin Autenticación o con Sesión Expirada (Excepción)
- **Dado que** un usuario no ha iniciado sesión o su token de acceso ha expirado,
- **Cuando** intenta acceder a la ruta `/generar_excelItemMadreCerti`,
- **Entonces** el sistema rechaza la petición por falta de credenciales de seguridad (`RN-GLO-001`),
- **Y** redirige al usuario a la pantalla de inicio de sesión con el mensaje de advertencia correspondiente (`MSG-FIJ-001`).

#### Escenario 3: Ejecución de Extracción sin Registros Certificados Disponibles (Control de Vacío)
- **Dado que** un usuario autenticado solicita la extracción y no existen obras que cumplan los criterios de certificación y corte de fechas,
- **Cuando** el modelo ejecuta la consulta y no retorna filas coincidentes,
- **Entonces** el sistema genera el archivo de salida con la cabecera correspondiente pero sin registros de datos,
- **Y** concluye la transmisión de forma limpia registrando la operación en la bitácora institucional (`MSG-FIJ-005`).
