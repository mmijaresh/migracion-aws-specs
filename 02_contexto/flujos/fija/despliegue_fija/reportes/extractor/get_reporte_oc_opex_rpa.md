---
title: "Flujo de Proceso - Extractor Reporte Detallado de Órdenes de Compra OPEX y Trazabilidad RPA"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-082"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/getReporteOcOpexRPA"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "getReporteOcOpexRPA"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte Detallado de Órdenes de Compra OPEX y Trazabilidad RPA (`/getReporteOcOpexRPA`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_OC_OPEX_DETALLE_RPA`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `getReporteOcOpexRPA`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getReporteOcOpexRPA`)  
> **Ruta Canónica:** `/getReporteOcOpexRPA` | **Permiso DB Vinculado:** Extractor (`extrac` [Permiso DB: 28])  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-082` (Extracción y Descarga de Reporte CSV de Órdenes de Compra OPEX y Monitoreo RPA)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza el proceso operativo de negocio y de extracción masiva en streaming del reporte detallado de órdenes de compra OPEX (Gasto Operativo) y su ciclo integral de automatización robótica RPA en formato CSV delimitado por tabulaciones (`reporte_robot_opex.csv`).

El servicio consolida y audita de forma unificada el gasto operativo de despliegue y mantenimiento de red:
1. **Órdenes de Compra de Gasto Operativo (OPEX):** Solicitudes generadas sobre proyectos operativos (`itemplan_solicitud_orden_compra` cruzado con `itemplan_x_solicitud_oc`, `planobra`, `subproyecto`, `proyecto`, `empresacolab` y `solicitud_orden_compra_estado`), evaluando cuentas OPEX/PEX (`cuenta_opex_pex`), líneas OPEX (`linea_opex`), centros de coste (`ceco`), áreas funcionales y periodos de servicio.
2. **Determinación Histórica y Dinámica de Contratos Marco:** Resolución del contrato marco aplicable según rangos de fecha de creación de la obra (`fecha_creacion`), material OPEX asignado (`5000025716` o `5000023732`), tipo de planta (`idTipoPlanta`: Celador o Planta Interna - PIN) y catálogo de preciarios (`pqt_tipo_preciario`).
3. **Monitoreo Integral de Automatización Robótica RPA:** Integración directa con los eventos de automatización en SAP/SRM (`log_tramas_rpa_oc` y `tipificacion_robot_rpa_oc`), discriminando si la solicitud viaja al robot (`flg_lleva_robot`), control de quiebres presupuestarios (`flg_presupuesto_oc` en 1, 2 o 3), marcas temporales de entrega y respuesta del robot, comentarios de gestión (`resp_robot`), tipificaciones técnicas (GETEC / HubLean), mensajes de error SRM y confirmaciones de descargo en SAP.

El extractor implementa una estricta segregación multi-tenant para salvaguardar la confidencialidad de la información entre Empresas Colaboradoras (EECC). Cuando el usuario pertenece a una contrata, el universo de solicitudes se acota rigurosamente a las obras bajo su asignación contractual.

### 1.2 Matriz RACI
La gobernanza y ejecución de este reporte involucra los siguientes perfiles operativos formalmente traducidos según el catálogo SSOT de Red Fija:

| Actividad Operativa / Fase | Gestor de Obra [Perfil: 92] | Jefe de Obra EECC [Perfil: 91] | Validador PQT [Perfil: 51] | Gestor VR [Perfil: 78] | Perfiles EECC Asignados [Perfiles: 5, 13, 17, 19, 22, 48] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción (`/getReporteOcOpexRPA`)** | **A / R** | C | I | I | **R** | **S** |
| **2. Verificación RBAC (Permiso DB: 28)** | I | I | I | I | I | **A / R** |
| **3. Filtro Multi-Tenant por Empresa Colaboradora** | I | I | I | I | C | **A / R** |
| **4. Consolidación de Órdenes OPEX y Monitoreo RPA** | I | I | I | I | I | **A / R** |
| **5. Generación de Stream Tabulado y Descarga CSV** | **A / R** | I | I | I | **A / R** | **A / R** |
| **6. Trazabilidad y Registro de Auditoría** | I | I | I | I | I | **A / R** |

* **R (Responsible):** Gestor de Obra o usuario de contratista EECC que solicita el reporte; HubLean Core ejecuta la consolidación y genera el flujo de datos.
* **A (Accountable):** Gestor de Obra responde por la conciliación de partidas OPEX, auditoría de órdenes generadas y resolución de rechazos en SRM/SAP.
* **S (Support):** HubLean provee el motor transaccional; Jefe de Obra EECC suministra la documentación sustentatoria de campo.
* **C (Consulted):** Perfiles EECC consultados ante discrepancias en precios unitarios o asignaciones de líneas OPEX.
* **I (Informed):** Roles informados sobre el estatus de tramitación robótica y generación de órdenes de compra OPEX.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Sesión Activa y Autenticada:** El usuario debe disponer de una sesión válida en la plataforma con credenciales vigentes (`RN-GLO-001`).
2. **Autorización RBAC:** Disponer del Permiso DB `28` (`extrac` / Extractor de Reportes) asignado en su matriz de privilegios (`RN-GLO-002`).
3. **Filtro Multi-Tenant para Contratistas:** Si el usuario pertenece a un perfil de contrata (`EECC [Perfil: 5]`, `EECC PIN [Perfil: 13]`, `EECC DUO [Perfil: 17]`, `EECC DISENO [Perfil: 19]`, `EECC BUSCADOR [Perfil: 22]` o `EECC MANTENIMIENTO [Perfil: 48]`), el sistema obtiene su identificador de empresa colaboradora de la sesión activa y restringe estrictamente la consulta a sus obras asignadas. Si el usuario pertenece a la operadora Telefónica (ej. `GESTOR DE OBRA [Perfil: 92]`), la extracción abarca el universo completo de contratistas a nivel nacional.
4. **Filtro de Perfiles de Automatización:** Cuando la consulta es ejecutada por un operador humano estándar (usuario no perteneciente a las cuentas del Robot RPA), el sistema enriquece automáticamente la salida con las 10 columnas especializadas de trazabilidad robótica y auditoría SRM (totalizando hasta 29 columnas).

### 2.2 Catálogo Maestro de Estados de Solicitud de Orden de Compra
El reporte clasifica el avance administrativo y financiero de las solicitudes OPEX según sus estados canónicos:

| ID Estado | Estado de Solicitud | Significado Operativo y Alcance en Negocio |
|:---:|:---|:---|
| 01 | `PENDIENTE` | Solicitud formulada y registrada, pendiente de evaluación presupuestal o envío a RPA. |
| 02 | `ATENDIDO` | Orden de compra generada exitosamente en SAP / SRM y vinculada al Itemplan. |
| 03 | `CANCELADO` | Solicitud anulada sin emisión de compromiso financiero ni afectación presupuestaria. |
| 04 | `EN PROCESO FIRMA` | Expediente remitido al circuito de visado y firma digital de los apoderados. |
| 05 | `RECHAZADO` | Solicitud observada por control de gestión, quiebre presupuestal no subsanado o error en SRM. |
| 06 | `DEVUELTO` | Expediente retornado a la etapa previa para corrección de partidas o asignación de CECO/Cuenta. |

### 2.3 Catálogo Maestro de Estaciones Técnicas de Red Fija (28 Estaciones)
Las órdenes de compra OPEX cubren servicios y adecuaciones sobre las 28 estaciones técnicas estandarizadas de infraestructura de Red Fija:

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

### 3.1 Modalidad Única: Extracción Masiva en Streaming y Descarga Directa CSV
La ejecución del extractor opera mediante un flujo directo de transmisión binaria hacia el cliente, optimizado para grandes volúmenes de datos:

1. **Paso 1: Solicitud de Extracción:** El operador selecciona el reporte de Órdenes de Compra OPEX RPA desde la consola unificada de extractores (`/extrac`), invocando el endpoint `/getReporteOcOpexRPA`.
2. **Paso 2: Validación de Identidad y Privilegios:** El orquestador backend valida la sesión activa del usuario y verifica la asignación del Permiso DB `28`. En caso de sesión expirada o inexistente, interrumpe el proceso emitiendo el mensaje de control correspondiente.
3. **Paso 3: Evaluación de Entorno Multi-Tenant:**
   - El sistema analiza la lista de perfiles asignados en la sesión activa (`idPerfilSession`).
   - Si detecta pertenencia a un perfil de contrata (`5`, `13`, `17`, `19`, `22`, `48`), recupera el identificador de su empresa colaboradora (`eeccSession`) y lo vincula como filtro restrictivo en la consulta.
   - Si el usuario pertenece a la operadora telefónica, el parámetro de empresa colaboradora se establece como nulo (`COALESCE`), habilitando la extracción global de todas las empresas colaboradoras.
4. **Paso 4: Evaluación de Visibilidad de Monitoreo Robótico:**
   - Se evalúa si el identificador del usuario coincide con las cuentas del Robot RPA.
   - Para usuarios humanos de gestión, auditoría y contratas, se incorpora a la cabecera el bloque de 10 columnas de trazabilidad robótica y gobernanza SRM (totalizando hasta 29 columnas).
5. **Paso 5: Configuración de Parámetros de Descarga y Stream:**
   - Se configuran las cabeceras HTTP de transferencia binaria con el nombre de archivo `reporte_robot_opex.csv`.
   - Se inicializa el descriptor de salida directa a memoria `php://output` para iniciar la transmisión continua sin sobrecargar la memoria RAM del servidor.
6. **Paso 6: Consulta Consolidada al Repositorio de Datos:**
   - El sistema invoca al modelo de reportes ejecutando la consulta unificada sobre órdenes de compra OPEX cruzando cuentas, líneas, centros de coste y determinación histórica de contratos marco.
   - Se cruzan los registros con los logs más recientes de tramas robóticas (`log_tramas_rpa_oc`) y tipificaciones oficiales de error.
7. **Paso 7: Escritura Tabulada y Formateo Decimal:**
   - Si la consulta retorna registros, se transmite la fila de cabecera canónica con delimitador tabulado (`\t`).
   - Se itera el cursor de resultados aplicando redondeo financiero estandarizado (`halfRound`) sobre el precio unitario (`precio_opex`) y la cantidad calculada (`cantidad`).
   - Se evalúa la existencia de quiebre presupuestal (`flg_presupuesto_oc` en 1, 2 o 3 para determinar `SI` / `NO`).
   - Se decodifican los caracteres a formato estándar y se transmite cada tupla directamente hacia el navegador del cliente.
8. **Paso 8: Cierre de Descriptor y Liberación de Memoria:**
   - Al concluir la transmisión de todas las filas, se cierra el descriptor `php://output` liberando los recursos de memoria asignados a la sesión de descarga.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SG_ACCESO [" FASE 1: Control de Acceso y Evaluación de Perfil "]
        Inicio(["🟢 Inicio: Solicitud de Extracción (/getReporteOcOpexRPA)"]) --> ValSesion["Validar Sesión Corporativa y Permiso DB 28"]
        ValSesion --> EvalPermiso{"¿Usuario Autorizado con Permiso DB 28?"}
        EvalPermiso -- "No" --> DenegarAcceso["🔴 Denegar Acceso y Notificar al Usuario con MSG-FIJ-001"]
        EvalPermiso -- "Sí" --> EvalEECC{"¿Perfil Pertenece a Contratista EECC?"}
        EvalEECC -- "Sí" --> SetFiltroEECC["Asignar Filtro Restrictivo por Empresa Colaboradora"]
        EvalEECC -- "No" --> SetFiltroNacional["Habilitar Extracción Global Multicontratista"]
    end

    subgraph SG_STREAMING [" FASE 2: Preparación de Canal y Consulta Unificada "]
        SetFiltroEECC --> EvalRobot{"¿Usuario Corresponde a Cuenta de Robot RPA?"}
        SetFiltroNacional --> EvalRobot
        EvalRobot -- "No (Usuario Humano)" --> HabilitarColRobot["Habilitar 10 Columnas de Trazabilidad Robótica"]
        EvalRobot -- "Sí (Robot RPA)" --> OmitirColRobot["Omitir Columnas de Trazabilidad Robótica"]
        HabilitarColRobot --> PrepHeaders["Configurar Cabeceras HTTP y Abrir Buffer de Salida"]
        OmitirColRobot --> PrepHeaders
        PrepHeaders --> ConsultarOrdenes["Consultar Órdenes OPEX y Tramas RPA en Repositorio"]
        ConsultarOrdenes --> EvalRegistros{"¿Existen Registros para la Extracción?"}
        EvalRegistros -- "No" --> FinSinDatos["Emitir Archivo Vacío y Cerrar Conexión"]
        FinSinDatos --> ConcluirVacio(["🔴 Conclusión sin Registros"])
    end

    subgraph SG_DESCARGA [" FASE 3: Transmisión Tabulada y Formateo Financiero "]
        EvalRegistros -- "Sí" --> EscribirCabecera["Escribir Cabecera Canónica (19 o 29 Columnas)"]
        EscribirCabecera --> IterarTuplas["Aplicar Redondeo Financiero y Transmitir Filas"]
        IterarTuplas --> CerrarBuffer["Cerrar Descriptor de Salida y Liberar Recursos"]
        CerrarBuffer --> FinDescarga(["🟢 Descarga Exitosa de reporte_robot_opex.csv"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor de Obra / Usuario EECC
    participant UI as Consola Web HubLean (/extrac)
    participant Ctrl as Controlador de Extracción
    participant Repo as Repositorio Maestro de Datos
    participant ServRPA as Componente de Trazabilidad Robótica

    Usuario ->> UI: 1. Selecciona descarga de Reporte de Órdenes de Compra OPEX RPA
    UI ->> Ctrl: 2. Petición de generación (/getReporteOcOpexRPA)
    Ctrl ->> Ctrl: 3. Valida credenciales de sesión activa y Permiso DB 28
    Ctrl ->> Ctrl: 4. Evalúa perfil de sesión y determina filtro multi-tenant por EECC
    Ctrl ->> Ctrl: 5. Evalúa si corresponde anexar bloque de monitoreo robótico RPA
    Ctrl ->> Ctrl: 6. Inicializa cabeceras HTTP de archivo reporte_robot_opex.csv
    Ctrl ->> Ctrl: 7. Abre descriptor de salida continua en memoria
    Ctrl ->> Repo: 8. Consulta unificada de solicitudes OPEX y contratos marco
    Repo ->> ServRPA: 9. Cruza últimas tramas de ejecución, respuestas SRM y quiebres presupuestales
    ServRPA -->> Repo: 10. Retorna información consolidada de automatización
    Repo -->> Ctrl: 11. Retorna cursor con conjunto consolidado de registros
    alt Existen Registros para Exportar
        Ctrl ->> UI: 12. Transmite cabecera canónica (hasta 29 columnas tabuladas)
        loop Por cada registro del cursor
            Ctrl ->> Ctrl: 13. Aplica redondeo financiero halfRound sobre montos y ratios
            Ctrl ->> UI: 14. Transmite tupla formateada en tiempo real
        end
        Ctrl ->> Ctrl: 15. Cierra descriptor de salida y libera recursos
        UI -->> Usuario: 16. Descarga finalizada en el equipo local
    else Sin Registros Disponibles
        Ctrl ->> Ctrl: 17. Cierra descriptor sin transmitir tuplas de datos
        UI -->> Usuario: 18. Descarga de archivo sin filas de contenido
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de la Invocación HTTP
El endpoint `/getReporteOcOpexRPA` opera como un servicio de extracción consolidada que genera la descarga directa del archivo sin requerir parámetros de formulario en la URL:

| Parámetro / Componente | Tipo de Parámetro | Método HTTP | Obligatoriedad | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| `Ruta /getReporteOcOpexRPA` | Endpoint URL | `GET / POST` | Obligatorio | Invoca la generación directa del reporte `reporte_robot_opex.csv`. |
| `Sesión de Usuario` | Cookie de Sesión / JWT | Cabecera HTTP | Obligatorio | Valida que el usuario tenga privilegios operativos asignados (`RN-GLO-001`, `RN-GLO-002`). |
| `idPerfilSession` | Variable de Sesión | Contexto Auth | Obligatorio | Determina si aplica restricción multi-tenant por perfil de empresa colaboradora. |
| `eeccSession` | Variable de Sesión | Contexto Auth | Condicional | Identificador de la contratista para acotar los datos en perfiles de contrata. |
| `idPersonaSession` | Variable de Sesión | Contexto Auth | Obligatorio | Identificador del usuario que permite determinar si se añaden las columnas de robot RPA. |

### 5.2 Estructura y Especificación de las 29 Columnas del Archivo CSV Generado
El archivo `reporte_robot_opex.csv` contiene exactamente hasta 29 columnas estructuradas (19 columnas base de la solicitud y contratación OPEX más 10 columnas especializadas de trazabilidad robótica):

| N° | Columna en Archivo CSV | Campo Origen en Base de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|---|---|---|---|
| 01 | `SOLICITUD` | `row->codigo_solicitud` | Alfanumérico (25) | Código único de la solicitud de orden de compra OPEX en el sistema. |
| 02 | `TRANSACCION` | `row->tipoSolicitud` | Texto (20) | Tipo de transacción: `CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULA POS OC`. |
| 03 | `FECHA CREACION` | `row->fecha_creacion` | Timestamp / Fecha | Fecha y hora en la que se formuló la solicitud de orden de compra. |
| 04 | `FECHA VALIDACION` | `row->fecha_valida` | Timestamp / Fecha | Fecha y hora en la que el expediente fue validado técnicamente. |
| 05 | `AREA FUNCIONAL` | `row->areafuncional` | Alfanumérico (30) | Área funcional de imputación contable de gasto operativo. |
| 06 | `CECO` | `row->ceco` | Alfanumérico (20) | Centro de Costo presupuestal asociado a la orden de compra OPEX. |
| 07 | `ORDEN DE COMPRA` | `row->orden_compra` | Alfanumérico (20) | Número oficial de orden de compra emitido por SAP. |
| 08 | `ESTADO SOLICITUD` | `row->estado_sol` | Texto (30) | Estado administrativo actual de la solicitud (`PENDIENTE`, `ATENDIDO`, etc.). |
| 09 | `ITEMPLAN` | `itemplan_desc(row->codigo_solicitud)` | Alfanumérico (13) | Código de obra único de Red Fija bajo nomenclatura estándar (`RN-FIJ-001`). |
| 10 | `TOTAL MO` | `row->round_1` | Numérico Decimal | Costo unitario o valorizado de mano de obra asociado a la solicitud. |
| 11 | `PROYECTO` | `row->proyectoDesc` | Texto (100) | Macro-proyecto de inversión u operación de telecomunicaciones asociado. |
| 12 | `SUBPROYECTO` | `row->subProyectoDesc` | Texto (100) | Subproyecto específico de ingeniería o despliegue. |
| 13 | `EECC` | `row->empresaColabDesc` | Texto (100) | Razón social de la Empresa Colaboradora responsable de la ejecución. |
| 14 | `CONTRATO MARCO` | `row->contratoMarco` | Alfanumérico (30) | Código del Contrato Marco resuelto según antigüedad de obra y material OPEX. |
| 15 | `CODIGO MATERIAL` | `row->nro_material_opex` | Alfanumérico (20) | Código de material o servicio catalogado para la orden de compra OPEX. |
| 16 | `P` | `rprecio_opex` | Numérico Decimal | Precio unitario pactado según el contrato marco y tipo de preciario. |
| 17 | `Q` | `rcantidad` | Numérico Decimal | Cantidad o volumen calculado resultante de dividir costo entre precio unitario. |
| 18 | `LINEA OPEX` | `row->linea_opex` | Alfanumérico (30) | Código descriptivo de la línea de gasto operativo asignada. |
| 19 | `PERIODO SERVICIO` | `row->fechaInicio` | Timestamp / Fecha | Fecha de inicio del periodo de prestación del servicio OPEX. |
| 20 | `VA ROBOT?` | `row->flg_lleva_robot` | Texto (2) | Indicador de elegibilidad para tramitación automática (`SI` o `NO`). |
| 21 | `QUIEBRES` | Calculado (`flg_presupuesto_oc`) | Texto (2) | Indica existencia de quiebre presupuestario (`SI` si el valor es 1, 2 o 3; `NO` en caso contrario). |
| 22 | `FyH Ult. Robot` | `row->fecha_entrega_robot` | Timestamp / Fecha | Fecha y hora en la que la orden fue despachada hacia el Robot RPA. |
| 23 | `FyH Rsp. Robot` | `row->fecha_act_robot` | Timestamp / Fecha | Fecha y hora en la que el Robot RPA devolvió respuesta de su gestión. |
| 24 | `Rsp. Robot` | `row->resp_robot` | Texto (255) | Mensaje o comentario de respuesta emitido por el proceso robótico RPA. |
| 25 | `TIPIFICACION` | `row->tipificacion_getec` | Texto (100) | Tipificación técnica asignada según el catálogo de fallas de GETEC. |
| 26 | `TIPI_HL` | `row->tipificacion_hublean` | Texto (100) | Tipificación operativa asignada según el catálogo interno de HubLean. |
| 27 | `MSJ SRM` | `row->msj_srm` | Texto (255) | Detalle del error o mensaje retornado por la pasarela SRM de SAP. |
| 28 | `DESCARGO ROBOT` | `row->descarga_robot` | Texto (2) | Confirmación de descargo exitoso ejecutado por el robot (`SI` o `NO`). |
| 29 | `FECHA DESCARGA ROBOT` | `row->fecha_robot_oc` | Timestamp / Fecha | Marca temporal en la que el robot concluyó el descargo en SAP. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida o expirada | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Redirección inmediata a pantalla de inicio de sesión | Su sesión ha expirado o no cuenta con autorización para acceder al extractor. |
| Privilegios insuficientes para extracción de datos | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Bloqueo de acceso al recurso y registro de advertencia | No dispone de los privilegios requeridos para descargar el reporte de órdenes de compra OPEX. |
| Falla de comunicación con el repositorio de datos | `MSG-FIJ-003` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la descarga y emisión de estado de error | Error interno al consultar las órdenes de compra OPEX. Reintente en unos minutos. |
| No se encontraron registros de órdenes de compra | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de archivo con cabecera sin filas de detalle | No existen registros de órdenes de compra OPEX disponibles para los filtros aplicados. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Sesión de Usuario):** El acceso al extractor exige que el usuario disponga de una sesión activa y autenticada en la plataforma.
* **`RN-GLO-002` (Autorización por Perfiles y Permisos RBAC):** Requiere que el usuario cuente con el Permiso DB `28` (`extrac` / Extractor de Reportes) habilitado en su matriz de privilegios.
* **`RN-FIJ-001` (Estructura Canónica de Itemplan):** Las obras reportadas deben apegarse estrictamente a la nomenclatura estándar de Itemplan de Red Fija (13 dígitos alfanuméricos).
* **`RN-FIJ-004` (Gobierno de Descargas Masivas y Multi-Tenant):** La extracción masiva de información operacional debe garantizar la segregación de datos por Empresa Colaboradora cuando el operador pertenezca a una contrata, registrar bitácora para auditoría y proteger el consumo de memoria mediante flujos de transmisión continua en memoria.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga Masiva de Órdenes de Compra OPEX y Trazabilidad RPA [HU-FIJ-082]
* **Propósito Operativo:** Proveer a los gestores de obra, analistas de operaciones y contratistas una herramienta de alta eficiencia para descargar en un archivo CSV consolidado el historial completo de solicitudes de órdenes de compra OPEX y su estado de tramitación en los robots RPA de SAP/SRM, facilitando el control de gasto operativo, análisis de contratos marco y la resolución ágil de rechazos.
* **Criterios de Entrada:** Invocación del servicio `/getReporteOcOpexRPA` por parte de un usuario con sesión activa y Permiso DB `28` habilitado en la plataforma.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa del operador (`RN-GLO-001`, `RN-GLO-002`).
  - Evaluar la lista de perfiles asignados; si el operador pertenece a una contratista EECC, fijar el parámetro de su empresa colaboradora para restringir la consulta (`RN-FIJ-004`).
  - Verificar si el usuario corresponde a una cuenta robótica; en caso de usuarios humanos, habilitar las 10 columnas adicionales de monitoreo RPA.
  - Ejecutar la consulta unificada de solicitudes de órdenes de compra OPEX cruzando cuentas contables, líneas de gasto, centros de coste y determinación histórica de contratos marco.
  - Inicializar las cabeceras HTTP de descarga binaria con el nombre `reporte_robot_opex.csv` y abrir el descriptor `php://output`.
  - Escribir la cabecera canónica (hasta 29 columnas) con separador tabulado y transmitir las tuplas aplicando redondeo financiero estandarizado (`halfRound`) sobre precios y cantidades.
  - Cerrar el descriptor de memoria al concluir la transmisión liberando los recursos del servidor.
* **Resultado y Efecto de Negocio:** Entrega exitosa del archivo `reporte_robot_opex.csv` en el navegador del operador conteniendo las columnas requeridas para auditoría presupuestaria de gasto operativo, control de quiebres y monitoreo robótico.
* 📌 *Traza Legacy de Verificación:* Método `getReporteOcOpexRPA()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getReporteOcOpexRPA()` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Conciliación Presupuestal y Control de Quiebres OPEX:** Proporciona visibilidad inmediata sobre solicitudes detenidas por falta de presupuesto en centros de coste para su ampliación oportuna ante Finanzas.
- **Monitoreo de Automatización RPA:** Permite a la mesa de soporte identificar rápidamente fallas recurrentes de comunicación en SAP SRM y tipificaciones GETEC/HubLean para su reprocesamiento.
- **Auditoría de Pagos y Liquidaciones:** Facilita la auditoría cruzada de órdenes de compra frente a certificaciones y contratos marco vigentes aplicables a las Empresas Colaboradoras.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa del Reporte para Usuario de Telefónica con Monitoreo Robótico (Happy Path Global)
* **Dado que** un Gestor de Obra de Telefónica con Permiso DB `28` ha iniciado sesión en la plataforma,
* **Cuando** solicita la extracción del reporte a través de la ruta `/getReporteOcOpexRPA`,
* **Entonces** el sistema genera y descarga el archivo `reporte_robot_opex.csv` conteniendo la información de todas las contratistas a nivel nacional con su cabecera completa de 29 columnas delimitadas por tabulación (incluyendo las 10 columnas de monitoreo robótico RPA).

#### Escenario 2: Descarga Restringida para Usuario de Empresa Colaboradora (Multi-Tenant)
* **Dado que** un usuario con perfil de Contratista (`EECC [Perfil: 5]`) y Permiso DB `28` accede a la ruta `/getReporteOcOpexRPA`,
* **Cuando** el sistema procesa la solicitud de extracción,
* **Entonces** restringe automáticamente la consulta al identificador de su empresa colaboradora y emite el archivo `reporte_robot_opex.csv` conteniendo exclusivamente las solicitudes y órdenes asignadas a su empresa.

#### Escenario 3: Bloqueo de Acceso por Falta de Permisos (Control de Seguridad)
* **Dado que** un usuario intenta acceder a la ruta `/getReporteOcOpexRPA` sin contar con el Permiso DB `28`,
* **Cuando** el orquestador backend valida los privilegios de la sesión,
* **Entonces** bloquea la descarga, no emite ningún archivo de datos y retorna el mensaje formal de error `MSG-FIJ-002`.

### 8.4 Bitácora de Control de Versiones

| Versión | Fecha | Autor / Rol | Descripción del Cambio |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-11-02 | CoE Arquitectura & Desarrollo | Creación y homologación formal del flujo Docs-as-Code de acuerdo con los estándares canónicos de 8 secciones: tabulación de las 29 columnas emitidas por backend (19 base y 10 condicionales de trazabilidad RPA), integración de la lógica multi-tenant de contratistas EECC, especificación de las 28 estaciones técnicas de Red Fija, diagramas Mermaid con lenguaje 100% gerencial y alineación con la Historia de Usuario `HU-FIJ-082`. |
