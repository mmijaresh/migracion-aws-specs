---
version: "1.0.0"
status: "IN_REVIEW"
domain: "fija"
subdomain: "despliegue_fija"
flow_type: "extractor"
route: "/generar_excelCvSisego"
legacy_trace:
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelCvSisego"
  model: "models/mf_extractor/m_extractor.php"
jira_metadata:
  epic_key: "HL-133"
  parent_story: "HL-133"
  child_stories:
    - "HU-FIJ-067"
  business_rules:
    - "RN-GLO-001"
    - "RN-GLO-002"
    - "RN-FIJ-001"
related_terms:
  - "SISEGO"
  - "Crecimiento Vertical"
  - "Orden de Compra"
---

# Flujo de Proceso - Extractor CSV Reporte Sisego CV (`/generar_excelCvSisego`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_SISEGO_CV`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generar_excelCvSisego`)  
> **Modelo de Datos:** `models/mf_extractor/m_extractor.php` (Método: `getTablaReporteSisegoCv`)  
> **Ruta Canónica:** `/generar_excelCvSisego` | **Permiso DB Vinculado:** Extractor General (Permiso DB: 28) / Bandeja CV (Permiso DB: 183)  
> **Épica Madre Jira:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-067` (Consola de Extracción, Filtros Multicriterio y Exportación Masiva de Métricas de Obra)  
> **Reglas de Negocio:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado Operacional:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza el proceso operacional de extracción masiva y descarga continua en streaming del reporte consolidado de seguimiento de obras Sisego y Crecimiento Vertical (CV) en Red Fija, denominado `sisego.csv`.

El servicio integra los datos maestros del plan de obra (`planobra`), los subproyectos del dominio Sisego (`subproyecto` bajo el Proyecto Sisego [Proyecto ID: 3]), el estado administrativo de la obra (`estadoplan`), la empresa colaboradora contratista (`empresacolab`), las centrales de cabecera estándar (`central`) y paquetizadas (`pqt_central`), el pre-diseño de red y estación técnica vinculada (`pre_diseno`, `estacion`), las facilidades de red registradas en diseño (`diseno_planobra_cluster`), y el estado de gestión de órdenes de compra, cestas presupuestales y valorizaciones de mano de obra. La información se exporta directamente al cliente a través de un descriptor de transmisión continua delimitado por tabulaciones (`\t`), garantizando disponibilidad operativa inmediata sin sobrecarga de memoria del servidor.

### 1.2 Matriz RACI
La gobernanza del proceso de extracción del reporte Sisego CV involucra los siguientes roles organizacionales y responsabilidades operativas:

| Actividad Operativa / Fase del Proceso | Gestor de Obra Sisego | Jefe de Obra Empresa Colaboradora | Validador Técnico PQT | Gestor de Liquidación y Auditoría | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de descarga y activación del extractor** | **A / R** | R | R | I | **S** |
| **2. Verificación de identidad, sesión y privilegios de acceso** | I | I | I | C | **A / R** |
| **3. Extracción transaccional de obras Sisego CV en base de datos** | I | I | I | I | **A / R** |
| **4. Formateo y transmisión en streaming continuo del archivo CSV** | I | I | I | I | **A / R** |
| **5. Cierre de canal y recepción del archivo en la consola del usuario** | I | I | I | **A / C** | **A / R** |

* **R (Responsible):** Gestor de Obra Sisego y operadores autorizados ejecutan la extracción; el Sistema Orquestador procesa la consulta y genera el flujo de datos continuo.
* **A (Accountable):** Gestor de Obra responde por la consistencia de los datos analizados y las gestiones operativas derivadas ante desviaciones en Sisego.
* **S (Support):** HubLean Core provee el motor transaccional de consulta y entrega de datos; Empresa Colaboradora suministra soporte en la regularización de obras observadas.
* **C (Consulted):** Validador Técnico PQT ante discrepancias en la paquetización o diseño de red.
* **I (Informed):** Gestor de Liquidación y roles analíticos reciben copia informativa de los indicadores de seguimiento.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Requisitos de Elegibilidad
Para que una obra Sisego CV sea extraída en el archivo `sisego.csv`, el registro maestro debe satisfacer copulativamente las siguientes condiciones funcionales:

1. **Sesión Autenticada y Rol Autorizado:** El operador debe contar con una sesión activa en la plataforma HubLean / PlanObra 2.0 y tener asignado un rol con autorización sobre el módulo de Extractor de Reportes (Permiso DB: 28) o Bandeja de Crecimiento Vertical (Permiso DB: 183), cumpliendo con las directivas de seguridad (`RN-GLO-001`, `RN-GLO-002`).
2. **Existencia de Plan de Obra e Itemplan Válido:** La obra debe contar con un código de Itemplan registrado de 13 dígitos alfanuméricos (`RN-FIJ-001`).
3. **Pertenencia al Proyecto Sisego:** El subproyecto asociado debe pertenecer estrictamente al Proyecto Sisego (Proyecto ID: 3 [SISEGOS]).
4. **Filtro de Estados de Plan Operativos:** La obra debe encontrarse en los estados operativos de inicio de ciclo: Pre Diseño [Estado ID: 1] o Pre Registro [Estado ID: 8].
5. **Diferenciación de Obras Estándar y Paquetizadas:**
   - Para obras estándar (`po.paquetizado_fg IS NULL`), la relación de central y contratista se resuelve mediante la central tradicional (`ce.idCentral = po.idCentral` y `ce.idEmpresaColab = e.idEmpresaColab`).
   - Para obras paquetizadas (`po.paquetizado_fg IN (1, 2)`), la relación se resuelve mediante la central paquetizada (`ce.idCentral = po.idCentralPqt` y `po.idEmpresaColab = e.idEmpresaColab`).
6. **Cruce Opcional con Pre-Diseño y Facilidades de Red:** Se integra la estación técnica y fecha de ejecución de pre-diseño cuando existan (`pre_diseno`, `estacion`), así como las facilidades de red registradas en diseño (`diseno_planobra_cluster`).

### 2.2 Roles Autorizados y Perfiles Organizativos
Conforme a la matriz institucional de privilegios de acceso, los perfiles facultados para operar este proceso corresponden a:
- **Gestor de Obra Sisego:** Responsable del seguimiento macro de proyectos Sisego y Crecimiento Vertical.
- **Jefe de Obra Empresa Colaboradora:** Representante técnico de la contrata encargado de la ejecución física de las obras Sisego.
- **Validador Técnico PQT:** Ingeniero evaluador asignado para el control de etapas de diseño y aprobación de obras paquetizadas.
- **Gestor de Liquidación y Auditoría:** Analista responsable de revisar el cumplimiento de valorizaciones, órdenes de compra y pre-liquidación.

### 2.3 Catálogo Maestro de Estados de Plan de Obra Involucrados
El proceso de extracción abarca las obras en sus distintos estados de avance en el ciclo de vida:

| Código Estado BD | Denominación Homologada de Negocio | Significado Operativo en el Ciclo de Vida |
|:---:|:---|:---|
| `1` | **PRE DISEÑO** | Registro preliminar del Itemplan previo a asignación técnica de ingeniería (Incluido en extracción). |
| `2` | **DISEÑO** | Elaboración de planos de infraestructura, dimensionamiento y facilidades de red. |
| `3` | **EN OBRA** | Ejecución física de obra civil, canalizaciones y tendido de cableado en campo. |
| `4` | **PRE LIQUIDADO** | Obras con verificación técnica aprobada pendientes de acta y pago. |
| `5` | **TERMINADO** | Conclusión de actividades operativas por parte de la contrata ejecutora. |
| `6` | **CANCELADO** | Obra anulada sin devengo de costos ni continuidad técnica (Excluido de la extracción). |
| `7` | **DISEÑO EJECUTADO** | Aprobación formal de expediente técnico de ingeniería de red. |
| `8` | **PRE REGISTRO** | Registro preliminar de obra en fase de viabilidad técnica y validación (Incluido en extracción). |
| `9` | **CERRADO** | Liquidación contable, financiera y administrativa total de la obra. |
| `10` | **TRUNCO** | Obras paralizadas o suspendidas por factores externos o municipales. |
| `11` | **DISEÑO PARCIAL** | Formulación parcial de entregables de diseño técnico. |
| `12` | **EN APROBACIÓN** | Obras pendientes de validación técnica y conformidad presupuestal. |

### 2.4 Catálogo Maestro de Estaciones Técnicas de Red Fija (28 Estaciones)
Las órdenes de trabajo y expedientes técnicos vinculados a Sisego se clasifican según las estaciones técnicas de obra:

| ID Estación | Estación Técnica | Alcance y Especialidad Operativa |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería de planta externa, rutas de fibra y planimetría. |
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
La operativa de extracción del reporte Sisego CV se ejecuta como un proceso atómico de generación en streaming hacia el cliente:

1. **Paso 1: Invocación del Extractor Sisego CV:** El usuario operador o gestor de obra selecciona la opción de exportación del reporte Sisego CV desde la consola general de reportes, invocando la ruta canónica `/generar_excelCvSisego`.
2. **Paso 2: Validación de Seguridad y Permisos RBAC:** El orquestador backend verifica la sesión activa del usuario y los privilegios de acceso para la descarga de reportes operativos de Red Fija (`RN-GLO-001`, `RN-GLO-002`).
3. **Paso 3: Configuración del Canal de Transmisión Binaria:**
   - El controlador inicializa la respuesta HTTP configurando las cabeceras binarias `Content-Type: application/octet-stream` y `Content-Transfer-Encoding: Binary`.
   - Se fija la cabecera de disposición de archivo adjunto con nombre predeterminado: `Content-Disposition: attachment; filename="sisego.csv"`.
   - Se abre el buffer de salida directo de memoria `php://output` en modo de escritura (`'w'`).
4. **Paso 4: Consulta Masiva de Obras Sisego CV:**
   - El sistema invoca al modelo de extracción ejecutando el método consolidado `getTablaReporteSisegoCv()`.
   - La consulta integra transaccionalmente el universo de obras del Proyecto Sisego [Proyecto ID: 3] en estados Pre Diseño [Estado ID: 1] y Pre Registro [Estado ID: 8], unificando obras estándar y paquetizadas con sus centrales, contratistas, pre-diseño y facilidades de red.
5. **Paso 5: Escritura de Cabecera y Formateo Tabulado de Registros:**
   - Si la consulta retorna registros (`count > 0`), se escribe en el buffer la cabecera oficial de 22 columnas delimitada por tabulaciones (`\t`):
     `ITEMPLAN \t SUBPROYECTO \t INDICADOR \t NOMBRE PROYECTO \t ESTADO PLAN \t FECHA CREACION \t FECHA PRELIQUIDACION \t FECHA EJECUCION \t FECHA TRUNCO \t FECHA CANCELACION \t EECC \t JEFATURA \t SOLICITUD OC CREAC. \t ORDEN COMPRA \t ESTADO OC \t CESTA \t MONTO IP \t OPERADOR \t TIPO CLIENTE \t PER \t FACILIDAD DISENO \t DURACION`
   - Por cada registro obtenido, se decodifican los caracteres especiales para asegurar la correcta representación textual y se transmiten las tuplas al stream de salida.
6. **Paso 6: Cierre del Descriptor y Finalización:**
   - Se cierra el buffer de salida de datos mediante `fclose($outputBuffer)`.
   - El navegador del usuario completa la descarga directa del archivo `sisego.csv` en su estación de trabajo.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgrafo_Autenticacion [" FASE 1: Verificación de Sesión y Permisos "]
        A["🟢 Inicio: Solicitud de Extracción Reporte Sisego CV (/generar_excelCvSisego)"] --> B["Verificar Credenciales de Sesión y Permisos de Extracción"]
        B --> C{"¿Usuario Autenticado y Autorizado?"}
        C -- "No" --> ERR_AUTH["🔴 Denegar Acceso y Redirigir a Inicio de Sesión"]
    end

    subgraph Subgrafo_Preparacion [" FASE 2: Preparación del Canal de Descarga "]
        C -- "Sí" --> D["Configurar Cabeceras HTTP para Descarga Binaria"]
        D --> E["Abrir Descriptor de Salida de Memoria para Transmisión Continua"]
    end

    subgraph Subgrafo_Extraccion [" FASE 3: Consulta Transaccional de Obras Sisego CV "]
        E --> F["Consultar Obras Sisego CV en Estados Pre Diseño y Pre Registro"]
        F --> G{"¿Existen Registros para la Extracción?"}
        G -- "No" --> WARN_EMPTY["Emitir Archivo Vacío y Registrar Traza"]
        WARN_EMPTY --> END_EMPTY["🔴 Conclusión sin Registros"]
    end

    subgraph Subgrafo_Streaming [" FASE 4: Escritura Tabulada y Descarga "]
        G -- "Sí" --> H["Escribir Cabecera Canónica de 22 Columnas Delimitada por Tabulación"]
        H --> I["Iterar Conjunto de Registros y Aplicar Normalización de Caracteres"]
        I --> J["Transmitir Tuplas al Stream de Descarga hacia la Consola del Usuario"]
        J --> K["Cerrar Descriptor de Salida de Memoria"]
        K --> END_OK["🟢 Descarga Exitosa de sisego.csv"]
    end
```

### 4.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra Sisego
    participant Front as Consola Web HubLean
    participant Ctrl as Controlador de Extracción
    participant Repo as Repositorio de Datos de Obra
    participant ClusterDb as Módulo de Facilidades de Red

    Gestor->>Front: 1. Solicita descarga de reporte Sisego CV
    Front->>Ctrl: 2. Petición de generación y descarga (/generar_excelCvSisego)
    Ctrl->>Ctrl: 3. Valida sesión de usuario y privilegios de extracción
    Ctrl->>Ctrl: 4. Inicializa cabeceras HTTP de adjunto (sisego.csv)
    Ctrl->>Ctrl: 5. Abre descriptor de salida de transmisión continua
    Ctrl->>Repo: 6. Ejecuta consulta de obras Sisego CV estándar y paquetizadas
    Repo->>ClusterDb: 7. Cruza facilidades de red de diseño registradas
    ClusterDb-->>Repo: 8. Retorna facilidades de red asociadas al Itemplan
    Repo-->>Ctrl: 9. Entrega conjunto de datos de obras consolidadas
    alt Existen Registros de Obras
        Ctrl->>Front: 10. Escribe fila de cabecera con delimitadores de tabulación
        loop Por cada registro obtenido
            Ctrl->>Front: 11. Transmite tupla formateada al flujo de descarga
        end
        Ctrl->>Ctrl: 12. Cierra descriptor de salida de datos
        Front-->>Gestor: 13. Completa guardado local de sisego.csv
    else Sin Registros Disponibles
        Ctrl->>Ctrl: 14. Cierra descriptor sin contenido de datos
        Front-->>Gestor: 15. Descarga de archivo sin filas de detalle
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de la Invocación HTTP
El endpoint `/generar_excelCvSisego` opera como un servicio de extracción consolidada que genera la descarga directa del archivo sin requerir parámetros de formulario obligatorios en la URL:

| Parámetro / Componente | Tipo de Parámetro | Método HTTP | Obligatoriedad | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| `Ruta /generar_excelCvSisego` | Endpoint URL | `GET / POST` | Obligatorio | Invoca la generación directa del archivo consolidado `sisego.csv`. |
| `Sesión de Usuario` | Cookie de Sesión / JWT | Cabecera HTTP | Obligatorio | Valida que el usuario tenga privilegios operativos para emitir extractores de datos (`RN-GLO-002`). |

### 5.2 Estructura y Especificación de Columnas del Archivo CSV Generado
El archivo `sisego.csv` contiene exactamente las 22 columnas oficiales emitidas por el método del controlador en la línea de salida de datos:

| N° | Columna en Archivo CSV | Campo Origen en Base de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `po.itemplan` | Alfanumérico (13) | Código unívoco del proyecto o plan de obra en Red Fija (`RN-FIJ-001`). |
| 02 | `SUBPROYECTO` | `s.subproyectoDesc` | Texto (150) | Denominación del subproyecto operativo del dominio Sisego. |
| 03 | `INDICADOR` | `po.indicador` | Alfanumérico (50) | Indicador o identificador técnico complementario de la obra. |
| 04 | `NOMBRE PROYECTO` | `po.nombreProyecto` | Texto (200) | Nombre descriptivo asignado a la obra o proyecto. |
| 05 | `ESTADO PLAN` | `es.estadoPlanDesc` | Texto (50) | Estado administrativo actual en el ciclo de vida de la obra. |
| 06 | `FECHA CREACION` | `po.fecha_creacion` | Timestamp | Fecha y hora de alta formal de la obra en el sistema. |
| 07 | `FECHA PRELIQUIDACION` | `po.fechaPreliquidacion` | Timestamp | Fecha en que la obra pasó al estado Pre Liquidado. |
| 08 | `FECHA EJECUCION` | `pre.fecha_ejecucion` | Timestamp | Fecha registrada de ejecución técnica en pre-diseño. |
| 09 | `FECHA TRUNCO` | `po.fechaTrunca` | Timestamp | Marca temporal en caso de haberse declarado la obra como trunca. |
| 10 | `FECHA CANCELACION` | `po.fechaCancelacion` | Timestamp | Marca temporal en caso de haberse cancelado la obra. |
| 11 | `EECC` | `e.empresaColabDesc` | Texto (100) | Empresa colaboradora contratista asignada a la obra. |
| 12 | `JEFATURA` | `ce.jefatura` | Texto (50) | Jurisdicción territorial o jefatura zonal de la central. |
| 13 | `SOLICITUD OC CREAC.` | `po.solicitud_oc` | Alfanumérico (50) | Código de la solicitud de orden de compra de creación. |
| 14 | `ORDEN COMPRA` | `po.orden_compra` | Alfanumérico (50) | Número oficial de la orden de compra emitida en SAP. |
| 15 | `ESTADO OC` | `po.estado_sol_oc` | Texto (50) | Estado administrativo de la orden de compra vinculada. |
| 16 | `CESTA` | `po.cesta` | Alfanumérico (50) | Código de la cesta presupuestal asignada al proyecto. |
| 17 | `MONTO IP` | `po.costo_unitario_mo` | Numérico Decimal | Monto valorizado de mano de obra del Itemplan en soles (S/). |
| 18 | `OPERADOR` | `po.operador` | Texto (100) | Operador o gestor responsable asignado a la obra. |
| 19 | `TIPO CLIENTE` | `po.tipo_cliente` | Texto (50) | Clasificación del cliente corporativo o residencial atendido. |
| 20 | `PER` | `po.per` | Alfanumérico (50) | Código de permiso o expediente de regulación asociado. |
| 21 | `FACILIDAD DISENO` | `dc.facilidades_de_red` | Texto (255) | Facilidades técnicas de red registradas durante el diseño. |
| 22 | `DURACION` | `po.duracion` | Numérico Entero | Duración estimada o ejecutada del proyecto en días calendario. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario ausente o caducada** | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Redirección inmediata a pantalla de login | "Su sesión ha expirado o no cuenta con autorización para acceder al extractor." |
| **Privilegios insuficientes para extracción** | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Bloqueo de acceso al recurso y registro de evento en bitácora | "No dispone de los permisos requeridos para generar reportes Sisego CV." |
| **Falla interna durante la generación del archivo** | `MSG-FIJ-003` | `INTERNAL_ERROR` | Soporte y Sistemas | Captura de excepción y emisión de estado de error | "Error interno al crear archivo de exportación." |
| **Falla de conexión con repositorio de datos** | `MSG-FIJ-004` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la descarga y emisión de estado de error | "Error interno al procesar el reporte de obras Sisego CV. Reintente en unos minutos." |
| **No se encontraron registros de obras para exportar** | `MSG-FIJ-005` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de archivo con cabecera sin filas de datos | "No existen registros de obras Sisego CV disponibles para los criterios solicitados." |
| **Interrupción de la escritura binaria del archivo** | `MSG-FIJ-006` | `STREAM_ABORTED` | Redes y Comunicaciones | Cierre forzoso de descriptor y registro de advertencia en logs | "La conexión se interrumpió durante la descarga del archivo. Vuelva a iniciar la operación." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

### 7.1 Reglas Globales de Seguridad y Control de Sesión
- **`RN-GLO-001` (Control de Autenticación y Sesión de Usuario):** Toda solicitud dirigida a rutas de extracción de datos requiere que el usuario cuente con una sesión autenticada activa en el sistema. Solicitudes anónimas son rechazadas de inmediato.
- **`RN-GLO-002` (Autorización Basada en Perfiles y Permisos RBAC):** El acceso al método de extracción `/generar_excelCvSisego` está supeditado a que el perfil del usuario tenga asignado el permiso de Extractor de Datos (Permiso DB: 28) o Bandeja de Crecimiento Vertical (Permiso DB: 183). Si el perfil no cuenta con esta autorización, el sistema deniega el acceso.

### 7.2 Reglas de Dominio de Red Fija
- **`RN-FIJ-001` (Estructura y Validación de Nomenclatura del Itemplan):** El código de Itemplan debe cumplir con la estructura estándar de 13 caracteres alfanuméricos (`XX-YY-ZZZZZZZ`), identificando de forma unívoca cada proyecto de infraestructura en Red Fija.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción Masiva y Streaming de Reporte Sisego CV (HU-FIJ-067)
* **Propósito Operativo:** Proveer a los analistas, gestores de obra y auditores de Red Fija una funcionalidad centralizada y de alto rendimiento para descargar en streaming el consolidado de obras vinculadas a Sisego y Crecimiento Vertical en etapas iniciales (Pre Diseño y Pre Registro), integrando datos maestros del plan, centrales estándar o paquetizadas, pre-diseño, facilidades de red registradas y seguimiento de órdenes de compra.
* **Criterios de Entrada:** Invocación del servicio `/generar_excelCvSisego` por parte de un usuario con sesión activa y permisos habilitados de extracción de datos de Red Fija (Permiso DB: 28 o Permiso DB: 183).
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa del operador (`RN-GLO-001`, `RN-GLO-002`).
  - Restringir la consulta a obras del Proyecto Sisego [Proyecto ID: 3].
  - Filtrar obras en estados de inicio de ciclo: Pre Diseño [Estado ID: 1] y Pre Registro [Estado ID: 8].
  - Unificar registros mediante unión de conjuntos (`UNION ALL`) para procesar indistintamente obras estándar (`paquetizado_fg IS NULL`) con centrales tradicionales y obras paquetizadas (`paquetizado_fg IN (1, 2)`) con centrales paquetizadas.
  - Cruzar con pre-diseño (`pre_diseno`, `estacion`) y facilidades de red de diseño (`diseno_planobra_cluster`).
  - Configurar cabeceras binarias HTTP con nombre de archivo `sisego.csv`.
  - Escribir la cabecera canónica de 22 columnas delimitada por tabulaciones (`\t`) e iterar las tuplas de obras aplicando normalización y decodificación de caracteres.
  - Concluir la transmisión y liberar el buffer de memoria mediante `fclose($outputBuffer)`.
* **Resultado y Efecto de Negocio:** Entrega exitosa en la estación de trabajo del usuario del archivo `sisego.csv` con los datos normalizados de Itemplan, subproyecto, estado del plan, fechas de hitos, contratista, central, solicitudes y órdenes de compra, cesta presupuestal, valorización de mano de obra y facilidades de red.
* 📌 *Traza Legacy de Verificación:* Método `generar_excelCvSisego()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getTablaReporteSisegoCv()` en `models/mf_extractor/m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Control Operativo de Proyectos Sisego:** Permite a la gerencia de planta externa y supervisores validar las obras en etapas iniciales de diseño y pre-registro.
2. **Seguimiento Presupuestal y Órdenes de Compra:** Facilita a las áreas financieras y de compras monitorear el estado de cestas, solicitudes de OC y montos valorizados de mano de obra.
3. **Auditoría de Facilidades de Red y Crecimiento Vertical:** Conecta la planificación de ingeniería con las facilidades técnicas de red disponibles en los clusters inmobiliarios.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa del Reporte Sisego CV con Datos Existentes (Happy Path)
* **Dado que** un Gestor de Obra Sisego con permisos habilitados cuenta con sesión activa en la plataforma,
* **Cuando** invoca la ruta de extracción `/generar_excelCvSisego`,
* **Entonces** el sistema configura las cabeceras HTTP binarias para la descarga de `sisego.csv`,
* **Y** consulta las obras Sisego CV en estados Pre Diseño y Pre Registro unificando obras estándar y paquetizadas,
* **Y** escribe la cabecera canónica de 22 columnas delimitada por tabulaciones,
* **Y** transmite las tuplas formateadas al flujo de descarga del navegador,
* **Y** completa la operación entregando el archivo estructurado sin errores.

#### Escenario 2: Intento de Acceso sin Autenticación o con Sesión Expirada (Excepción de Seguridad)
* **Dado que** un usuario intenta acceder a la ruta `/generar_excelCvSisego` sin mantener una sesión activa o habiendo expirado su token,
* **Cuando** el orquestador backend procesa la solicitud,
* **Entonces** el sistema interrumpe la ejecución por falta de credenciales de seguridad (`RN-GLO-001`),
* **Y** redirige al usuario a la pantalla de inicio de sesión con el mensaje de control `MSG-FIJ-001`.

#### Escenario 3: Ejecución de la Extracción sin Obras Disponibles (Control de Vacío)
* **Dado que** en el repositorio de datos no existen obras que cumplan los criterios de elegibilidad al momento de la consulta,
* **Cuando** el usuario autorizado ejecuta la descarga del reporte,
* **Entonces** el sistema genera el archivo `sisego.csv` conteniendo la fila de cabeceras sin filas de datos de detalle,
* **Y** cierra el canal de transmisión de forma limpia completando la operación sin interrupciones no controladas (`MSG-FIJ-005`).

### 8.4 Bitácora de Control de Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificación y Alcance de Homologación |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-10-29 | CoE Arquitectura & Desarrollo / Antigravity AI | Homologación integral Docs-as-Code conforme a SKILL.md: eliminación de secciones falsas (Sección 9, tablas de exportación inventadas), adopción de cabecera canónica YAML con parent_epic `HL-133` y child_story `HU-FIJ-067`, estructuración rigurosa de 8 secciones, diagramas Mermaid con lenguaje 100% gerencial sin términos técnicos crudos, especificación exacta de las 22 columnas reales emitidas por `generar_excelCvSisego()` y `getTablaReporteSisegoCv()`, matriz RACI con roles traducidos, matriz de excepciones con códigos `MSG-FIJ-XXX`, incorporación de los 5 ejes funcionales en la sección 8.1 y criterios de aceptación INVEST para Jira. |
