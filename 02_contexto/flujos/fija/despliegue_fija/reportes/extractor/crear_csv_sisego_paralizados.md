---
title: "Flujo de Proceso - Extractor CSV Sisego Paralizados"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-271"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/downSiPar"
  controller: "cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor CSV Sisego Paralizados (`/downSiPar`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_SISEGO_PARALIZADOS`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio / Área Operativa:** Despliegue Fija (`despliegue_fija`) / Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Consola de Extracción Unificada / HubLean  
> **Controlador Backend Legacy:** `controllers/cf_extractor/C_extractor.php` (Método: `crearCSVSisegoParalziados`)  
> **Permiso de Sistema:** Permiso `28` (`extrac`) | **Ruta de Descarga:** `/downSiPar`  
> **Épica Madre Jira:** `HL-133` (Mantenimiento de Proyectos y Despliegue Fija)  
> **Historia Hija Jira:** `HU-FIJ-271` (Extracción y Auditoría de Obras Sisego Paralizadas)  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001` (Nomenclatura Canónica de Obra), `RN-FIJ-004` (Regla de Quiebres y Paralizaciones)  
> **Estado Operativo:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso
Proveer un mecanismo formal, centralizado y de alta eficiencia para la generación y descarga masiva del archivo de auditoría de obras del proyecto Sisegos que se encuentran o han registrado eventos de paralización operativa en la Red Fija. El flujo garantiza la compilación integral del historial de paralizaciones y reactivaciones, la visibilidad de los costos involucrados (valorizaciones de Mano de Obra y requerimientos financieros adicionales), la disponibilidad presupuestal por Elemento PEP y el estado vigente del expediente, asegurando trazabilidad absoluta mediante auditoría transaccional de descargas.

### 1.2 Alcance Operativo
El alcance abarca la totalidad de las obras pertenecientes al proyecto Sisegos (Proyecto ID: 3 [SISEGOS]), integrando la información histórica y vigente de paralizaciones registradas en la plataforma de gestión de obras de Planta Externa. Aplica transversalmente a la gestión territorial y central de Telefónica del Perú y sus Empresas Colaboradoras (EECC), facilitando insumos críticos para la toma de decisiones presupuestales, comités de quiebres y reprogramación de despliegues.

### 1.3 Gobernanza y Matriz RACI
De acuerdo con el catálogo maestro de roles, perfiles y políticas de Segregación de Funciones (SoD) de Red Fija (`01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md`), la gobernanza operativa del proceso se estructura formalmente como sigue:

| Actividad Operativa / Fase de Gestión | Gestor de Territorio Sisegos | Gestor de Redes / Despliegue | Jefe de Área de Ingeniería y Obras | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción y Auditoría de Paralizados** | **A / R** | R | I | **S** |
| **2. Verificación de Privilegios de Acceso y Sesión** | I | I | I | **R / S** |
| **3. Compilación y Consolidación de Saldos y Motivos** | I | I | I | **R** |
| **4. Generación, Streaming de Datos y Registro de Auditoría** | I | I | **A** | **R** |

*Definición de Roles RACI:*
- **A (Accountable):** Responsable final de la exactitud de los datos y de la gestión operativa de las obras paralizadas (Gestor de Territorio Sisegos / Jefatura de Ingeniería y Obras).
- **R (Responsible):** Encargado operativo de solicitar la exportación o del componente ejecutor automatizado.
- **S (Support):** Plataforma y servicios de soporte que procesan la transacción y entregan el flujo de datos.
- **I (Informed):** Roles que reciben reportes derivados o alertas de auditoría sobre las exportaciones ejecutadas.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
Para la ejecución conforme del flujo de extracción se deben cumplir las siguientes condiciones de entrada:
1. **Autenticación Válida:** El usuario debe contar con una sesión activa en la plataforma de gestión, respaldada por credenciales corporativas y token de sesión válido (`RN-GLO-001`).
2. **Autorización Funcional:** El perfil del usuario debe poseer asignado el Permiso `28` (`extrac`), correspondiente a la consola de extractores y reportes de gestión de obras.
3. **Existencia de Obras Asociadas:** El repositorio maestro debe contener obras asociadas al proyecto Sisegos (Proyecto ID: 3 [SISEGOS]) que registren vínculos con la entidad de paralización y su respectivo catálogo de motivos de quiebre.

### 2.2 Catálogo Maestro de Subproyectos del Proyecto Sisegos
El universo de extracción comprende exclusivamente las obras pertenecientes a los subproyectos catalogados bajo el macro-proyecto Sisegos (Proyecto ID: 3 [SISEGOS]), conforme al Catálogo Maestro SSOT:

| N° | ID Subproyecto | Denominación Oficial de Negocio | Plazo Operativo Estándar | Alcance de Red / Tipología |
|:---:|:---:|:---|:---:|:---|
| 01 | `13` | Empresas | 30 días calendario | Conectividad corporativa para clientes empresariales |
| 02 | `14` | Negocio | 30 días calendario | Despliegue comercial para el segmento medianas empresas |
| 03 | `15` | Mayorista | 30 días calendario | Conexiones de alta capacidad para operadores mayoristas |
| 04 | `82` | Cotizaciones | 30 días calendario | Obras originadas por estudios de factibilidad Sisego |
| 05 | `87` | 2017 Empresas | 30 días calendario | Obras de cartera histórica segmento corporativo |
| 06 | `88` | 2017 Negocio | 30 días calendario | Obras de cartera histórica segmento negocios |
| 07 | `89` | 2017 Mayorista | 30 días calendario | Obras de cartera histórica segmento mayorista |
| 08 | `280` | Pilot | 30 días calendario | Pilotos de validación de soluciones tecnológicas |
| 09 | `446` | Replanteo Sisegos | 30 días calendario | Proyectos de rediseño y rectificación de trazas |
| 10 | `474` | NAP Express Verde | 30 días calendario | Conexión rápida de cajas de distribución óptica verde |
| 11 | `475` | NAP Express Amarilla | 30 días calendario | Conexión rápida de cajas de distribución óptica amarilla |
| 12 | `480` | Empresas & Negocios 1510 | 30 días calendario | Despliegue especializado de líneas dedicadas |
| 13 | `483` | Despliegue FO - Cluster | 30 días calendario | Construcción de infraestructura troncal por racimos |
| 14 | `484` | Proy. Migración Cobre a Fibra | 30 días calendario | Modernización de accesos legados a fibra óptica |
| 15 | `489` | NAP Express Gris | 30 días calendario | Distribución óptica en zonas de intervención gris |
| 16 | `583` | Mayorista - OPEX | 30 días calendario | Operaciones de infraestructura con gasto corriente mayorista |
| 17 | `619` | Empresas - OPEX | 30 días calendario | Intervenciones bajo presupuesto operativo para empresas |
| 18 | `620` | Negocio - OPEX | 30 días calendario | Intervenciones bajo presupuesto operativo para negocios |
| 19 | `664` | Empresas - TV | 30 días calendario | Despliegue de servicios audiovisuales corporativos |
| 20 | `695` | Empresas OPEX - TV | 30 días calendario | Mantenimiento y soporte de enlaces de televisión empresarial |

### 2.3 Catálogo Representativo de Motivos de Paralización y Quiebre
Toda paralización registrada en el flujo se clasifica obligatoriamente bajo el Catálogo Maestro de Motivos de Red Fija (`motivo`), tipificando el origen del impedimento operativo:

| N° | ID Motivo | Denominación del Motivo de Bloqueo | Tipología de Responsabilidad | Impacto en Ejecución de Obra |
|:---:|:---:|:---|:---:|:---|
| 01 | `1` | Causa Cliente | Imputable al Cliente / Solicitante | Detención de obras por falta de facilidades del cliente |
| 02 | `2` | Pedido del Negocio | Comercial / Dirección Telefónica | Paralización por solicitud de reestructuración comercial |
| 03 | `3` | Oposición de Vecinos | Entorno Social / Comunitario | Suspensión de tendido de cable o postería por terceros |
| 04 | `4` | Energía | Suministro Eléctrico / Concesionaria | Falta de acometida eléctrica para encendido de nodos |
| 05 | `5` | Local No Habilitado | Infraestructura Física de Sitio | Instalaciones civiles no preparadas para albergar equipos |
| 06 | `6` | Sitio Caído | Falla de Red Existente | Contingencia de red activa que impide maniobras de empalme |
| 07 | `7` | Sin Gabinete | Logística / Equipamiento | Falta de disponibilidad de gabinetes de protección |
| 08 | `8` | Pendiente Permiso | Entidades Municipales / MTC | Ausencia de licencia municipal para canalización |
| 09 | `9` | Contingencia | Eventos de Fuerza Mayor | Clima adverso, desastres o interferencias operacionales |
| 10 | `10` | Insuficiencia de Datos | Diseño / Ingeniería Inicial | Discrepancias cartográficas entre campo y proyecto |
| 11 | `11` | Sin Presupuesto (PEP) | Capacidad Financiera / Presupuesto | Saldo PEP insuficiente para cobertura de Mano de Obra |
| 12 | `12` | Pendiente de Agenda | Coordinación de Campo | Espera de franja horaria autorizada con el abonado |
| 13 | `13` | No Hay Contactos | Gestión de Enlace con Cliente | Imposibilidad de coordinar acceso con el contacto local |
| 14 | `15` | Local / Ambiente No Habilitado | Facilidades Internas | Ausencia de canaletas o energía estabilizada interna |
| 15 | `16` | Pendiente Cliente | Negociación y Aceptación | Dilación en la suscripción del acta de compromiso |

### 2.4 Catálogo de Estados Operativos de Obra
Las obras asociadas a los registros de paralización transitan por los estados oficiales del ciclo de vida de Planta Externa:

| N° | ID Estado Plan | Denominación del Estado | Significado y Control Operativo |
|:---:|:---:|:---|:---|
| 01 | `1` | Pre Diseño | Fase de estudio de factibilidad y levantamiento técnico preliminar |
| 02 | `2` | Diseño | Elaboración formal de la ingeniería de detalle y planos de tendido |
| 03 | `3` | En Obra | Despliegue físico en terreno por parte de la contratista asignada |
| 04 | `4` | Terminado | Conclusión técnica de la infraestructura y pruebas operativas |
| 05 | `6` | Cancelado | Anulación definitiva de la obra por inviabilidad o desistimiento |
| 06 | `7` | Diseño Ejecutado | Culminación y aprobación de planos de diseño para pase a construcción |
| 07 | `9` | Pre Liquidado | Conformidad de trabajos en terreno y preparación de liquidación |
| 08 | `10` | Trunco | Cierre forzoso de obra por inviabilidad operativa insuperable |
| 09 | `18` | Suspendido | Detención transitoria ordenada por supervisión o comités de control |
| 10 | `19` | En Licencia | Gestión activa de permisos ante municipalidades o entidades |
| 11 | `20` | En Aprobación | Revisión de cotizaciones y valorizaciones para autorización de inicio |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa desde Consola de Reportes
El proceso opera bajo una modalidad directa de compilación y transmisión de flujo de datos, invocada desde el catálogo central de reportes analíticos de la plataforma:

1. **Paso 1 (Acceso a la Consola de Gestión):**
   - El analista o gestor operativo accede a la consola unificada de extractores del sistema (`vf_extractor/v_extractor.php`).
   - El sistema orquestador valida la identidad del operador y verifica que cuente con el perfil habilitado para la descarga de reportes operativos (`Permiso 28`).

2. **Paso 2 (Invocación de la Descarga de Paralizados):**
   - El operador localiza el componente rotulado como **"Paralizados"** dentro de la sección de reportes de Sisegos e inicia la acción de descarga mediante la ruta `/downSiPar`.
   - La plataforma inicializa el canal de streaming estableciendo los encabezados MIME correspondientes para la transferencia binaria de archivos CSV tabulares (`Content-Type: application/octet-stream`, `Content-Disposition: attachment; filename="Sisegos_Paralizacion.csv"`).

3. **Paso 3 (Compilación Dinámica de Registros en Repositorio Maestro):**
   - El motor de datos ejecuta la consolidación de obras de Sisegos que presenten eventos registrados en la bitácora de paralización.
   - Cruza la información del Itemplan, código de indicador Sisego, denominación de subproyecto, motivo formal de paralización, fechas de registro y reactivación, valorizaciones acumuladas de Mano de Obra, montos faltantes requeridos para culminación y saldos presupuestales disponibles en el Elemento PEP.
   - Ordena cronológicamente los registros por código de obra y fecha de asiento.

4. **Paso 4 (Streaming de Salida y Sanitización de Caracteres):**
   - El servicio procesa secuencialmente cada registro en bloques de memoria, aplicando conversión y sanitización de caracteres especiales a formato UTF-8 para garantizar legibilidad en planillas de cálculo.
   - Escribe dinámicamente la fila de cabecera con los 11 campos oficiales y transfiere de manera progresiva cada registro hacia el flujo de salida del navegador del usuario.

5. **Paso 5 (Auditoría de Descarga y Cierre de Canal):**
   - Al concluir el volcado total de registros, el orquestador registra un asiento de auditoría en la bitácora transaccional de seguimiento bajo el concepto unificado `EXTRACTOR/PARALIZACION SISEGOS`, capturando el identificador del usuario, la estampa de tiempo y la operación completada.
   - Se libera el canal de transmisión y concluye la descarga en el equipo local del operador.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart por Fases)

```mermaid
flowchart TD
    subgraph Fase_Acceso [" Fase 1: Acceso y Validación de Credenciales "]
        n_inicio(["🟢 Inicio: Operador accede a Consola de Extractores"]) --> n_val_permiso{"¿Usuario cuenta con Permiso de Extractor?"}
        n_val_permiso -- "No Autorizado" --> n_bloqueo["Rechazar Acceso y Redirigir a Pantalla de Autenticación"]
        n_bloqueo --> n_fin_err(["🔴 Acceso Denegado"])
        n_val_permiso -- "Acceso Conforme" --> n_consola["Cargar Consola de Gestión de Reportes"]
    end

    subgraph Fase_Solicitud [" Fase 2: Solicitud de Extracción de Datos "]
        n_consola --> n_click_rep["Operador selecciona Reporte Sisegos Paralizados"]
        n_click_rep --> n_prep_stream["Configurar Cabeceras de Archivo CSV y Canal de Transmisión"]
    end

    subgraph Fase_Procesamiento [" Fase 3: Consolidación y Transmisión de Datos "]
        n_prep_stream --> n_query_par["Consolidar Registros de Paralizaciones de Proyectos Sisegos"]
        n_query_par --> n_eval_datos{"¿Existen Registros para la Consulta?"}
        n_eval_datos -- "Sin Registros" --> n_empty_file["Generar Archivo Vacío con Fila de Encabezados"]
        n_eval_datos -- "Registros Encontrados" --> n_gen_header["Escribir Encabezados de Columnas Oficiales"]
        n_gen_header --> n_loop_data["Iterar Registros y Sanitizar Texto UTF-8 hacia el Canal"]
        n_loop_data --> n_close_buffer["Cerrar Canal de Transmisión de Datos"]
        n_empty_file --> n_close_buffer
    end

    subgraph Fase_Auditoria [" Fase 4: Registro de Auditoría y Entrega "]
        n_close_buffer --> n_log_track["Registrar Asiento de Auditoría en Bitácora Transaccional"]
        n_log_track --> n_dl_complete["Descarga Exitosa del Archivo en Navegador del Operador"]
        n_dl_complete --> n_fin_ok(["🟢 Fin: Extracción Concluida Conforme"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Interacción de Componentes)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Gestor Sisegos
    participant Interfaz as Consola de Extractores (UI)
    participant Orquestador as Servicio de Extracción (Backend)
    participant Repositorio as Base de Datos de Obras
    participant Auditoria as Bitácora de Trazabilidad

    Operador->>Interfaz: Solicita descarga de Reporte Sisegos Paralizados
    Interfaz->>Orquestador: Invoca endpoint de generación de archivo (/downSiPar)
    Orquestador->>Orquestador: Valida sesión activa y credenciales de usuario
    Orquestador->>Repositorio: Consulta obras de Sisegos con historial de paralizaciones
    Repositorio-->>Orquestador: Retorna conjunto de registros consolidados y saldos
    Orquestador->>Interfaz: Establece cabeceras binarias y transmite encabezados de columna
    loop Por cada registro consolidado
        Orquestador->>Interfaz: Transmite fila formateada y codificada en canal de datos
    end
    Orquestador->>Auditoria: Registra evento de descarga exitosa (EXTRACTOR/PARALIZACION SISEGOS)
    Auditoria-->>Orquestador: Confirma asiento de auditoría registrado
    Orquestador-->>Interfaz: Cierra canal de transmisión de datos
    Interfaz-->>Operador: Archivo Sisegos_Paralizacion.csv descargado en equipo local
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación y Filtros de Extracción
El servicio opera mediante una extracción masiva no parametrizada por interfaz gráfica, extrayendo de manera determinista la totalidad de obras del macro-proyecto Sisegos que cuenten con historial en el registro de paralizaciones:

| Parámetro / Control UI | Tipo de Componente | Origen de Datos / Regla | Comportamiento y Validación |
|---|---|---|---|
| Invocador de Descarga | Enlace Directo / Botón | Consola de Reportes (`downSiPar`) | Dispara la llamada HTTP GET sin parámetros adicionales. |
| Filtro de Proyecto | Criterio de Negocio Fijo | Catálogo Maestro (Proyecto ID: 3 [SISEGOS]) | Confinamiento estricto a la cartera de obras Sisegos. |
| Ordenamiento de Datos | Parámetro Interno SQL | `itemplan ASC, fechaRegistro ASC` | Agrupación ordenada cronológicamente por código de obra. |

### 5.2 Estructura Canónica del Archivo de Salida (`Sisegos_Paralizacion.csv`)
La matriz de datos generada contiene exactamente 11 columnas ordenadas, verificadas en el código fuente físico del modelo de datos:

| N° | Columna del Archivo | Tipo de Dato | Formato de Salida | Significado Operativo y Regla de Negocio |
|:---:|:---|:---:|:---:|:---|
| 01 | `ITEMPLAN` | Alfanumérico | Texto (13 caracteres) | Código unívoco del plan de obra de Red Fija (`RN-FIJ-001`). |
| 02 | `SUBPROYECTO` | Alfanumérico | Texto descriptivo | Nombre oficial del subproyecto Sisego asociado a la obra. |
| 03 | `INDICADOR` | Alfanumérico | Texto | Identificador comercial del servicio o solicitud en Sisego. |
| 04 | `FECHA PARALIZACION` | Fecha | `DD-MM-YYYY` | Fecha y hora en que se registró formalmente la paralización. |
| 05 | `FECHA DESPARALIZACION` | Fecha | `DD-MM-YYYY` | Fecha en que se levantó el quiebre y se reactivó la obra (o nulo). |
| 06 | `MOTIVO` | Alfanumérico | Texto en Mayúsculas | Descripción formal del motivo de quiebre según catálogo maestro. |
| 07 | `COSTO TOTAL PO` | Numérico Decimal | Formato moneda (`0,000.00`) | Monto total valorizado acumulado de Órdenes de Trabajo (PO). |
| 08 | `MONTO FALTANTE` | Numérico Decimal | Formato moneda (`0,000.00`) | Importe económico adicional requerido para culminar la obra. |
| 09 | `PEP` | Alfanumérico | Código PEP (24 caracteres) | Código del Elemento PEP financiero imputado a la inversión. |
| 10 | `DISPONIBLE PEP` | Numérico Decimal | Formato moneda (`0,000.00`) | Saldo presupuestal remanente disponible en la bolsa del PEP. |
| 11 | `ESTADO` | Alfanumérico | `ACTIVO` / `INACTIVO` | Situación de la paralización (`ACTIVO`: paralizada, `INACTIVO`: reactivada). |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin sesión activa en la plataforma | `MSG-FIJ-001` | `HTTP 302 / Redirect` | CoE Seguridad y Accesos | Redirección inmediata hacia la pantalla de inicio de sesión | "Su sesión ha expirado o no cuenta con credenciales activas. Por favor ingrese nuevamente." |
| Usuario sin Permiso de Extractor asignado | `MSG-FIJ-002` | `HTTP 403 / Forbidden` | CoE Seguridad y Accesos | Bloqueo de invocación y denegación de acceso | "Acceso denegado: Su perfil no cuenta con permisos para descargar este reporte." |
| Falla interna de compilación del archivo | `MSG-FIJ-003` | `EXIT_ERROR / Exception` | CoE Soporte Técnico TI | Interrupción controlada de la ejecución y retorno de error | "Error interno al crear archivo de sisegos paralizados." |
| Inexistencia de registros de paralización | `MSG-FIJ-004` | `HTTP 200 / Empty Set` | Operaciones y Despliegue Fija | Emisión de archivo con fila de cabeceras sin filas de datos | "Descarga completada: No se registran obras paralizadas para el criterio consultado." |
| Interrupción de conectividad durante streaming | `MSG-FIJ-005` | `SocketException` | Infraestructura Cloud | Cierre y descarte del socket de transmisión | "Error de conectividad en la transmisión del archivo consolidado." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Accesos y Segregación de Funciones (RBAC / SoD)
1. **Validación de Credenciales:** La invocación del servicio exige que la sesión cuente con un token de autenticación íntegro y vigente (`RN-GLO-001`).
2. **Validación de Autorizaciones:** El sistema exige la titularidad del Permiso `28` (`extrac`), reservado para roles autorizados de planificación, control y gestión de obras.
3. **Restricción de Perfiles Inactivos:** Queda estrictamente inhabilitada la ejecución del proceso para perfiles deprecados o en estado inactivo del sistema legado, debiendo operar exclusivamente bajo perfiles nuevos y autorizados.

### 7.2 Auditoría Transaccional Obligatoria
Cada evento de extracción de datos dispara de manera automática e indivisible el registro de auditoría en la tabla de bitácora del sistema (`log_tracking`):
- **Módulo / Acción Auditada:** `EXTRACTOR/PARALIZACION SISEGOS`.
- **Datos de Trazabilidad Registrados:** Identificador del usuario que ejecuta la acción, dirección IP de origen, fecha y hora de la transacción y estado del procesamiento.
- **Inmutabilidad:** Los registros de auditoría no pueden ser alterados ni eliminados por los operadores de negocio.

### 7.3 Concurrencia y Eficiencia en Gestión de Memoria
Para garantizar estabilidad operativa ante extracciones de alto volumen de datos:
- El procesamiento se ejecuta en modalidad streaming directo (`php://output`), evitando la carga completa del universo de registros en memoria RAM del servidor.
- La consulta SQL se optimiza mediante lectura sin bloqueo de tablas transaccionales, impidiendo degradación en la operación concurrente de registro de obras.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga de Obras Sisego Paralizadas (`HU-FIJ-271`)
- **Propósito Operativo:** Permitir a los gestores de infraestructura y analistas de despliegue exportar de forma estructurada y en tiempo real el universo de obras del proyecto Sisegos que presentan paralizaciones operativas, consolidando motivos de quiebre, valorizaciones y disponibilidades de presupuesto para auditoría y comités de obra.
- **Criterios de Entrada:** Invocación autenticada al servicio de exportación con Permiso `28` activo.
- **Lógica de Decisión y Reglas de Negocio:**
  - Filtrar obras asociadas estrictamente a los subproyectos del macro-proyecto Sisegos (Proyecto ID: 3 [SISEGOS]).
  - Obtener el historial completo de paralizaciones vinculadas a cada Itemplan.
  - Asignar la denominación textual en mayúsculas del motivo de quiebre correspondiente desde el catálogo maestro (`motivo`).
  - Formatear importes monetarios a dos decimales con separador de miles.
  - Traducir el indicador de vigencia de la paralización (`1` a `ACTIVO`, `0` a `INACTIVO`).
  - Registrar evento de auditoría en bitácora tras la entrega conforme del archivo.
- **Resultado y Efecto de Negocio:** Archivo CSV descargado en el navegador del operador con 11 columnas estandarizadas y registro de trazabilidad asentado en el sistema.
- 📌 *Traza Legacy de Verificación:* Endpoint `/downSiPar` en controlador `cf_extractor/C_extractor.php` (Método: `crearCSVSisegoParalziados`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos generados por este extractor alimentan directamente:
- **Comités de Control de Quiebres:** Análisis de obras detenidas por causas imputables a clientes, terceros o falta de facilidades municipales para priorización de gestiones de desbloqueo.
- **Planificación Presupuestal (Capex / Opex):** Evaluación de obras paralizadas por insuficiencia de saldos en Elementos PEP (`Motivo 11: SIN PRESUPUESTO_(PEP)`) para asignación de bolsas financieras compensatorias.
- **Tableros de Inteligencia Operacional:** Insumo consolidado para cálculo de tiempos promedio de paralización y tasas de reactivación en la Red Fija.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa de Auditoría de Paralizados (Happy Path)
- **Dado que** un Gestor de Territorio Sisegos con sesión activa y Permiso `28` se encuentra en la consola de reportes,
- **Cuando** presiona la opción de descarga de "Paralizados" invocando la ruta `/downSiPar`,
- **Entonces** el sistema inicia la transferencia binaria del archivo `Sisegos_Paralizacion.csv`, conteniendo la fila de cabecera con las 11 columnas oficiales y las obras de Sisegos ordenadas por código de obra y fecha,
- **Y** registra de manera exitosa el evento de auditoría en la bitácora transaccional bajo la etiqueta `EXTRACTOR/PARALIZACION SISEGOS`.

#### Escenario 2: Restricción de Descarga por Expiración de Sesión de Usuario (Excepción de Seguridad)
- **Dado que** un usuario intenta invocar directamente el endpoint de descarga `/downSiPar`,
- **Pero** su sesión de trabajo ha expirado o no presenta token de autenticación válido,
- **Cuando** el servidor procesa la solicitud,
- **Entonces** se bloquea la ejecución de la consulta de datos,
- **Y** el sistema redirige al usuario a la pantalla de login desplegando el mensaje `MSG-FIJ-001`: *"Su sesión ha expirado o no cuenta con credenciales activas. Por favor ingrese nuevamente."*.

#### Escenario 3: Generación de Archivo sin Registros de Paralización (Flujo Alternativo)
- **Dado que** no existen obras de Sisegos que presenten registros de quiebre en la base de datos para la consulta,
- **Cuando** el operador autorizado invoca la descarga de paralizados,
- **Entonces** el sistema genera y descarga el archivo `Sisegos_Paralizacion.csv` incluyendo únicamente la fila con las 11 cabeceras de columnas,
- **Y** asienta la auditoría de consulta en el registro transaccional sin producir excepciones en el servicio.
