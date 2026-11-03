---
version: "1.0.0"
status: "IN_REVIEW"
domain: "fija"
subdomain: "despliegue_fija"
flow_type: "extractor"
route: "/generar_excelCvSiom"
legacy_trace:
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelCvSiom"
  model: "models/mf_extractor/M_extractor.php"
jira_metadata:
  epic_key: "HL-133"
  parent_story: "HU-FIJ-067"
  child_stories:
    - "HU-FIJ-067"
related_terms:
  - "SIOM"
  - "SIROPE"
---

# Flujo de Proceso - Extractor CSV Reporte SIOM CV (`/generar_excelCvSiom`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_SIOM_CV`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generar_excelCvSiom`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getBandejaSiom`)  
> **Ruta Canónica:** `/generar_excelCvSiom` | **Permiso DB Vinculado:** Extractor (`extrac` [Permiso DB: 28])  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-067` (Consola de Extracción, Filtros Multicriterio y Exportación Masiva de Métricas de Obra)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza el proceso operacional de extracción masiva y descarga continua en streaming del reporte consolidado de seguimiento de obras en la plataforma externa SIOM (Sistema de Información de Obras y Mantenimiento) y proyectos de Crecimiento Vertical / Red Fija, denominado `reporte_siom.csv`.

El servicio integra los datos maestros del plan de obra (`planobra`), proyectos (`proyecto`) y subproyectos (`subproyecto`), las órdenes de trabajo y solicitudes SIOM vinculadas (`siom_obra`), la central de cabecera (`central`), la empresa colaboradora contratista (`empresacolab`), las estaciones técnicas de ejecución (`estacion`), el estado operativo de la obra (`estadoplan`), la gestión de licencias municipales activas (`itemplan_estacion_licencia_det`), el avance de obra por estación (`itemplanestacionavance`), el registro de auditoría de usuarios (`usuario`) y el estado actualizado de la orden de trabajo en SIROPE (`sirope_orden_trabajo`). De forma complementaria, audita la traza de descarga en el log de seguimiento institucional (`logTrack`), garantizando visibilidad transversal de las órdenes y su sincronización operativa con los sistemas externos de planta externa e interna.

### 1.2 Matriz RACI
La gobernanza del proceso de extracción del reporte SIOM CV involucra los siguientes roles organizacionales y responsabilidades operativas:

| Actividad Operativa / Fase | Gestor de Obra | Jefe de Obra EECC | Validador PQT | Gestor VR | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Invocación de Extracción del Reporte SIOM CV** | **A / R** | C | I | I | **S** |
| **2. Verificación de Permisos y Control de Sesión RBAC** | I | I | I | I | **A / R** |
| **3. Extracción de Órdenes SIOM y Cruce Multi-Sistema** | I | I | I | I | **A / R** |
| **4. Generación de Stream y Descarga de Archivo CSV** | **A / R** | I | I | I | **A / R** |
| **5. Auditoría de Trazabilidad en Bitácora y Registro de Log** | I | I | I | I | **A / R** |

* **R (Responsible):** Gestor de Obra ejecuta la extracción y analiza el estado de sincronización de las obras; el Sistema Orquestador procesa la consulta y genera el flujo de datos continuo.
* **A (Accountable):** Gestor de Obra responde por la consistencia de los datos reportados y las gestiones derivadas ante desfases en SIOM o SIROPE.
* **S (Support):** Sistema Orquestador HubLean provee el motor transaccional de consulta y entrega de datos; Jefe de Obra EECC suministra soporte en la regularización de órdenes observadas en campo.
* **C (Consulted):** Validador PQT ante discrepancias en partidas o paquetizado asociadas a la orden.
* **I (Informed):** Gestor VR y roles analíticos reciben copia informativa de los indicadores de seguimiento de obra.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Criterios de Elegibilidad
Para que una obra y sus órdenes de trabajo sean extraídas en el reporte SIOM CV, el registro maestro debe satisfacer copulativamente las siguientes condiciones funcionales:

1. **Sesión Autenticada y Rol Autorizado:** El operador debe contar con una sesión activa en la plataforma HubLean / PlanObra 2.0 y tener asignado un rol con autorización sobre el módulo de Extractor de Reportes (`extrac` [Permiso DB: 28]), bajo el cumplimiento de las políticas de control de acceso (`RN-GLO-001`, `RN-GLO-002`).
2. **Existencia de Plan de Obra e Itemplan Activo:** La obra debe contar con un código de Itemplan registrado de 13 dígitos alfanuméricos (`RN-FIJ-001`), vinculado a proyectos y subproyectos formalmente dados de alta.
3. **Exclusión de Obras Canceladas:** El plan de obra no debe encontrarse en estado Cancelado [6] (`po.idEstadoPlan != 6`), garantizando que la reportería se enfoque exclusivamente en iniciativas activas, en curso o terminadas.
4. **Vinculación con Órdenes SIOM:** Debe existir al menos un registro asociado en la tabla de obras SIOM (`siom_obra`) coincidente con el Itemplan y con estado operativo vigente (`so.estado IS NULL`).
5. **Filtrado por Ámbito de Empresa Colaboradora (EECC):** Si el usuario en sesión pertenece a una contrata específica, el motor restringe la visibilidad de los datos a las obras asignadas a dicha empresa colaboradora, diferenciando obras estándar de proyectos de Crecimiento Vertical (CV).

### 2.2 Catálogo Maestro de Estados de Plan de Obra Involucrados
El proceso de extracción abarca las obras en sus distintos estados de avance en el ciclo de vida:

| Código Estado | Nombre del Estado Operativo | Descripción y Alcance de Negocio |
|:---:|:---|:---|
| `1` | `Pre Diseño` | Registro preliminar del Itemplan previo a asignación técnica de ingeniería. |
| `2` | `Diseño` | Etapa de formulación de planos, replanteo y dimensionamiento de red. |
| `3` | `En Obra` | Ejecución física de obra civil, canalizaciones y tendido de cableado en campo. |
| `4` | `Terminado` | Conclusión de actividades operativas por parte de la contrata ejecutora. |
| `5` | `Cerrado` | Liquidación contable, financiera y administrativa total de la obra. |
| `6` | `Cancelado` | Obra anulada sin devengo de costos ni continuidad técnica (Excluido de la extracción). |
| `7` | `Diseño Ejecutado` | Aprobación de expediente técnico de ingeniería de red. |
| `8` | `Pre Registro` | Registro preliminar de obra en fase de viabilidad técnica y validación. |
| `9` | `Pre Liquidado` | Obras con verificación técnica aprobada pendientes de acta y pago. |
| `10` | `Trunco` | Obras paralizadas o suspendidas por factores externos o municipales. |
| `11` | `Diseño Parcial` | Formulación parcial de entregables de diseño técnico. |
| `12` | `En Aprobación` | Obras pendientes de validación técnica y conformidad presupuestal. |

### 2.3 Catálogo Maestro de Estaciones Técnicas de Red Fija (28 Estaciones)
Las órdenes de trabajo y expedientes técnicos vinculados a SIOM se clasifican según las estaciones técnicas de obra:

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
La operativa de extracción del reporte SIOM CV se ejecuta como un proceso atómico de generación en streaming hacia el cliente:

1. **Paso 1 (Invocación del Extractor SIOM CV):** El usuario operador o gestor de obra selecciona la opción de exportación del reporte SIOM CV desde la consola general de reportes o enlace parametrizado, ejecutando la solicitud hacia `/generar_excelCvSiom`.
2. **Paso 2 (Validación de Seguridad y Autenticación):** El orquestador backend verifica la sesión activa del usuario y los privilegios de acceso para la descarga de reportes operativos de obra (`RN-GLO-001`, `RN-GLO-002`).
3. **Paso 3 (Preparación del Stream de Descarga Binaria):**
   - El controlador inicializa la respuesta HTTP configurando las cabeceras binarias `Content-Type: application/octet-stream` y `Content-Transfer-Encoding: Binary`.
   - Se fija la cabecera de disposición de archivo adjunto con nombre predeterminado: `Content-Disposition: attachment; filename="reporte_siom.csv"`.
   - Se abre el buffer de salida directo de memoria `php://output` en modo de escritura (`'w'`).
4. **Paso 4 (Consulta Masiva al Repositorio de Datos):**
   - El sistema invoca al modelo de extracción ejecutando el método consolidado `getBandejaSiom()`.
   - La consulta integra transaccionalmente el plan de obra (`planobra`), proyectos y subproyectos (`proyecto`, `subproyecto`), la estación técnica (`estacion`), la central de cabecera (`central`), la empresa colaboradora (`empresacolab`), las órdenes SIOM (`siom_obra`), las licencias municipales asociadas (`itemplan_estacion_licencia_det`), el usuario de registro (`usuario`), el avance de obra (`itemplanestacionavance`) y el estado actualizado en SIROPE (`sirope_orden_trabajo`).
   - Se aplica automáticamente el filtro de seguridad según el perfil del usuario para restringir las obras a su contrata correspondiente.
5. **Paso 5 (Escritura de Cabecera y Formateo de Registros):**
   - Si la consulta retorna registros (`count > 0`), se escribe en el buffer la cabecera oficial de 20 columnas delimitada por tabulaciones (`\t`):
     `ITEMPLAN \t INDICADOR \t PROYECTO \t SUBPROYECTO \t ESTADO PLAN \t EECC \t PTR \t FEC. REGISTRO \t USUARIO REGISTRO \t ESTACION \t JEFATURA \t MDF \t EECC \t CODIGO SIOM \t FECHA REGISTRO SIOM \t ULTIMO ESTADO \t FECHA ULTIMO ESTADO \t LICENCIA \t FECHA REGISTRO LICENCIA \t ESTADO SIROPE`
   - Por cada fila del resultado, se sanitiza la cadena mediante decodificación de caracteres para garantizar la correcta representación de tildes y caracteres especiales, escribiendo de forma secuencial las tuplas al stream de salida.
6. **Paso 6 (Registro en Bitácora y Finalización):**
   - Se cierra el buffer de salida de datos.
   - El orquestador ejecuta el registro de auditoría en la bitácora institucional mediante el módulo de seguimiento (`logTrack('EXTRACTOR/SIOM')`), registrando la ruta, el usuario y la marca temporal de la descarga.
   - El navegador del usuario completa la recepción del archivo `reporte_siom.csv`.
   - En caso de ocurrir una excepción inesperada durante la generación, el orquestador captura el error retornando la notificación de falla interna correspondiente.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgrafo_Autenticacion [" FASE 1: Verificación de Sesión y Permisos "]
        A["🟢 Inicio: Solicitud de Extracción Reporte SIOM CV (/generar_excelCvSiom)"] --> B["Verificar Credenciales de Sesión y Permisos de Extracción"]
        B --> C{"¿Usuario Autenticado y con Permiso Válido?"}
        C -- "No" --> ERR_AUTH["🔴 Denegar Acceso y Redirigir a Inicio de Sesión"]
    end

    subgraph Subgrafo_Preparacion [" FASE 2: Preparación del Canal de Descarga "]
        C -- "Sí" --> D["Configurar Cabeceras HTTP para Descarga Binaria"]
        D --> E["Abrir Descriptor de Salida de Memoria para Transmisión Continua"]
    end

    subgraph Subgrafo_Extraccion [" FASE 3: Consulta Transaccional de Órdenes y Cruce de Sistemas "]
        E --> F["Consultar Órdenes SIOM con Datos de Obra, Licencias y Estado SIROPE"]
        F --> G{"¿Existen Registros para la Extracción?"}
        G -- "No" --> WARN_EMPTY["Emitir Archivo Vacío y Registrar Traza"]
        WARN_EMPTY --> END_EMPTY["🔴 Conclusión sin Registros"]
    end

    subgraph Subgrafo_Streaming [" FASE 4: Escritura Tabulada, Trazabilidad y Descarga "]
        G -- "Sí" --> H["Escribir Cabecera Canónica de 20 Columnas Delimitada por Tabulación"]
        H --> I["Iterar Conjunto de Registros y Aplicar Normalización de Caracteres"]
        I --> J["Transmitir Tuplas al Stream de Descarga hacia la Consola del Usuario"]
        J --> K["Cerrar Descriptor de Salida y Registrar Auditoría de Operación"]
        K --> END_OK["🟢 Descarga Exitosa de reporte_siom.csv"]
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
    participant SiropeDb as Sub-Sistema SIROPE
    participant Track as Bitácora de Trazabilidad

    Gestor->>Front: 1. Solicita descarga de reporte SIOM CV
    Front->>Ctrl: 2. Petición de generación y descarga (/generar_excelCvSiom)
    Ctrl->>Ctrl: 3. Valida sesión de usuario y privilegios de extracción
    Ctrl->>Ctrl: 4. Inicializa cabeceras HTTP de adjunto (reporte_siom.csv)
    Ctrl->>Ctrl: 5. Abre descriptor de salida de transmisión continua
    Ctrl->>Repo: 6. Ejecuta consulta de obras, órdenes SIOM y licencias
    Repo->>SiropeDb: 7. Consulta estado actualizado de la orden de trabajo
    SiropeDb-->>Repo: 8. Retorna último estado operativo registrado en SIROPE
    Repo-->>Ctrl: 9. Entrega conjunto de datos de obras consolidadas
    alt Existen Registros de Obras
        Ctrl->>Front: 10. Escribe fila de cabecera con delimitadores de tabulación
        loop Por cada registro obtenido
            Ctrl->>Front: 11. Transmite tupla formateada al flujo de descarga
        end
        Ctrl->>Ctrl: 12. Cierra descriptor de salida de datos
        Ctrl->>Track: 13. Registra evento de extracción en bitácora (EXTRACTOR/SIOM)
        Front-->>Gestor: 14. Completa guardado local de reporte_siom.csv
    else Sin Registros Disponibles
        Ctrl->>Ctrl: 15. Cierra descriptor sin contenido de datos
        Ctrl->>Track: 16. Registra evento de auditoría en bitácora
        Front-->>Gestor: 17. Descarga de archivo sin filas de detalle
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de la Invocación HTTP
El endpoint `/generar_excelCvSiom` opera como un servicio de extracción consolidada que genera la descarga directa del archivo sin requerir parámetros de formulario obligatorios en la URL:

| Parámetro / Componente | Tipo de Parámetro | Método HTTP | Obligatoriedad | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| `Ruta /generar_excelCvSiom` | Endpoint URL | `GET / POST` | Obligatorio | Invoca la generación directa del archivo consolidado `reporte_siom.csv`. |
| `Sesión de Usuario` | Cookie de Sesión / JWT | Cabecera HTTP | Obligatorio | Valida que el usuario tenga privilegios operativos para emitir extractores de datos (`RN-GLO-002`). |
| `Ámbito EECC en Sesión` | Variable de Sesión | Contexto Interno | Opcional | Filtra automáticamente las obras según la empresa colaboradora del usuario. |

### 5.2 Estructura y Especificación de Columnas del Archivo CSV Generado
El archivo `reporte_siom.csv` contiene exactamente las 20 columnas oficiales emitidas por el método del controlador en la línea de salida de datos:

| N° | Columna en Archivo CSV | Campo Origen en Base de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `po.itemplan` | Alfanumérico (13) | Código unívoco del proyecto o plan de obra en Red Fija (`RN-FIJ-001`). |
| 02 | `INDICADOR` | `po.indicador` | Alfanumérico (50) | Indicador o identificador técnico complementario de la obra. |
| 03 | `PROYECTO` | `pro.proyectoDesc` | Texto (150) | Denominación formal del proyecto institucional asociado. |
| 04 | `SUBPROYECTO` | `sp.subProyectoDesc` | Texto (150) | Clasificación del subproyecto operativo de telecomunicaciones. |
| 05 | `ESTADO PLAN` | `ep.estadoPlanDesc` | Texto (50) | Estado administrativo actual en el ciclo de vida del plan de obra. |
| 06 | `EECC` | `ec.empresaColabDesc` | Texto (100) | Empresa colaboradora contratista asignada a la ejecución de la obra. |
| 07 | `PTR` | `so.ptr` | Alfanumérico (30) | Código de la petición de trabajo (PTR) vinculada a la obra. |
| 08 | `FEC. REGISTRO` | `so.fechaRegistro` | Timestamp | Fecha y hora del registro de la orden de trabajo en SIOM. |
| 09 | `USUARIO REGISTRO` | `concat(u.nombres, ...)` | Texto (150) | Nombre completo del usuario responsable del registro transaccional. |
| 10 | `ESTACION` | `e.estacionDesc` | Texto (100) | Estación técnica de infraestructura donde se realiza la intervención. |
| 11 | `JEFATURA` | `c.jefatura` | Texto (50) | Jurisdicción territorial o jefatura zonal de la central de cabecera. |
| 12 | `MDF` | `c.codigo` | Alfanumérico (10) | Código técnico del distribuidor principal (MDF) de la central telefónica. |
| 13 | `EECC` | `ec.empresaColabDesc` | Texto (100) | Replicación del nombre de la contratista ejecutora según la central. |
| 14 | `CODIGO SIOM` | `so.codigoSiom` | Alfanumérico (50) | Identificador unívoco de la orden de trabajo en la plataforma SIOM. |
| 15 | `FECHA REGISTRO SIOM` | `so.fechaRegistro` | Timestamp | Fecha de alta formal de la orden de trabajo en SIOM. |
| 16 | `ULTIMO ESTADO` | `so.ultimo_estado` | Texto (50) | Último estado transaccional reportado por la plataforma SIOM. |
| 17 | `FECHA ULTIMO ESTADO` | `so.fecha_ultimo_estado` | Timestamp | Marca temporal de la última actualización de estado en SIOM. |
| 18 | `LICENCIA` | `CASE flg_lic` | Numérico (0/1) | Indicador de existencia de licencia municipal tramitada (1: Sí, 0: No). |
| 19 | `FECHA REGISTRO LICENCIA` | `ed.fecha_registro` | Timestamp | Fecha de registro formal del expediente de licencia municipal. |
| 20 | `ESTADO SIROPE` | `subconsulta sirope` | Texto (50) | Último estado operacional registrado en el subsistema de planta SIROPE. |

### 5.3 Atributos Complementarios del Modelo de Datos
La consulta de extracción evalúa condiciones adicionales de trazabilidad e indicadores de obra:

| Atributo Relacional | Origen de Datos | Tipo de Dato | Utilidad Operativa y de Auditoría |
|---|---|---|---|
| `id_siom_obra` | `siom_obra.id_siom_obra` | Numérico Entero | Identificador secuencial interno de la orden en la base de datos local. |
| `porcentaje` | `itemplanestacionavance.porcentaje` | Numérico Decimal | Porcentaje físico de avance ejecutado en la estación técnica. |
| `idEmpresaColabCV` | `central.idEmpresaColabCV` | Numérico Entero | Identificador de contratista especializada en Crecimiento Vertical. |
| `idTipoSubProyecto` | `subproyecto.idTipoSubProyecto` | Numérico Entero | Distingue obras estándar (tipo 1) de Crecimiento Vertical (tipo 2). |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida o expirada | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Redirección a la pantalla de autenticación de usuarios | "Su sesión ha expirado o no cuenta con autorización para acceder al extractor." |
| Privilegios insuficientes para extracción de datos | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Bloqueo de acceso al recurso y registro de evento en bitácora | "No dispone de los permisos requeridos para generar reportes de órdenes SIOM." |
| Falla interna durante la generación del archivo | `MSG-FIJ-003` | `INTERNAL_ERROR` | Soporte y Sistemas | Captura de excepción y emisión de estado de error | "Error interno, al crear archivo" |
| Falla de comunicación con el repositorio de datos | `MSG-FIJ-004` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la descarga y emisión de estado de error | "Error interno al procesar el reporte de órdenes SIOM. Reintente en unos minutos." |
| No se encontraron registros de órdenes para exportar | `MSG-FIJ-005` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de archivo con cabecera sin filas de datos | "No existen registros de órdenes SIOM disponibles para los criterios solicitados." |
| Interrupción prematura del flujo de transmisión | `MSG-FIJ-006` | `STREAM_ABORTED` | Redes y Comunicaciones | Cierre forzoso de descriptor y registro de advertencia en logs | "La conexión se interrumpió durante la descarga del archivo. Vuelva a iniciar la operación." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

### 7.1 Reglas Globales de Seguridad y Control de Sesión
- **`RN-GLO-001` (Control de Autenticación y Sesión de Usuario):** Toda solicitud dirigida a rutas de extracción de datos requiere que el usuario cuente con una sesión autenticada activa en el sistema. Solicitudes anónimas son rechazadas de inmediato.
- **`RN-GLO-002` (Autorización Basada en Perfiles y Permisos RBAC):** El acceso al método de extracción `/generar_excelCvSiom` está supeditado a que el perfil del usuario tenga asignado el permiso de Extractor de Datos (`extrac` [Permiso DB: 28]). Si el perfil no cuenta con esta autorización, el sistema deniega el acceso.

### 7.2 Reglas de Dominio de Red Fija
- **`RN-FIJ-001` (Estructura y Validación de Nomenclatura del Itemplan):** El código de Itemplan debe cumplir con la estructura estándar de 13 caracteres alfanuméricos (`XX-YY-ZZZZZZZ`), identificando de forma unívoca cada proyecto de infraestructura en Red Fija.
- **`RN-FIJ-004` (Consistencia y Validación de Estados Operativos de Obra):** La extracción de reportes consolidados evalúa únicamente obras activas y vigentes, excluyendo las obras en estado Cancelado [6] y aplicando las reglas de segregación por empresa colaboradora para contratistas externas.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción Masiva y Descarga de Reporte SIOM CV (HU-FIJ-067)
* **Propósito Operativo:** Proveer a los analistas, gestores de obra y auditores una funcionalidad centralizada y de alto rendimiento para descargar en streaming el consolidado de obras vinculadas a SIOM y proyectos de Crecimiento Vertical, integrando el estado de licencias y el seguimiento operativo en SIROPE.
* **Criterios de Entrada:** Invocación del servicio `/generar_excelCvSiom` por parte de un usuario con sesión activa y permisos habilitados de extracción de datos de Red Fija.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa del operador (`RN-GLO-001`, `RN-GLO-002`).
  - Identificar la empresa colaboradora asociada a la sesión para aplicar filtros de visibilidad (`RN-FIJ-004`).
  - Consultar en el repositorio maestro las obras vigentes con órdenes SIOM, excluyendo aquellas en estado Cancelado [6].
  - Generar el descriptor binario de salida con nombre de archivo `reporte_siom.csv`.
  - Escribir la cabecera canónica de 20 columnas con delimitador de tabulación e iterar las tuplas de obras aplicando normalización de caracteres.
  - Registrar la traza de auditoría en la bitácora mediante `logTrack('EXTRACTOR/SIOM')`.
  - Concluir la transmisión y liberar el buffer de memoria.
* **Resultado y Efecto de Negocio:** Entrega exitosa en el equipo del usuario del archivo `reporte_siom.csv` con los datos normalizados de Itemplan, código SIOM, contratista, central, fechas de registro, estados de orden, licencias y estado SIROPE.
* 📌 *Traza Legacy de Verificación:* Método `generar_excelCvSiom()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getBandejaSiom()` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Monitoreo de Sincronización SIOM / PlanObra:** Permite a los gestores de obra identificar órdenes desfasadas o no tramitadas oportunamente en la plataforma externa SIOM.
- **Seguimiento de Licencias Municipales en Obras:** Facilita la fiscalización de obras en ejecución que cuentan o carecen de permisos de vía pública tramitados ante las entidades ediles.
- **Control Operativo de Planta Externa SIROPE:** Conecta la evolución del plan de obra con el avance reportado en las cuadrillas de campo a través de las órdenes de trabajo de SIROPE.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa del Reporte SIOM CV con Datos Existentes (Happy Path)
- **Dado que** un Gestor de Obra cuenta con sesión activa y permiso de Extractor de Datos habilitado,
- **Cuando** invoca la ruta de extracción `/generar_excelCvSiom`,
- **Entonces** el sistema configura las cabeceras HTTP binarias para la descarga de `reporte_siom.csv`,
- **Y** consulta las obras activas vinculadas a órdenes SIOM en el repositorio de datos,
- **Y** escribe la cabecera canónica de 20 columnas delimitada por tabulaciones,
- **Y** transmite las tuplas formateadas al stream de descarga del navegador,
- **Y** registra el evento en la bitácora de auditoría institucional (`logTrack`), completando la descarga con estado exitoso.

#### Escenario 2: Intento de Acceso sin Autenticación o con Sesión Expirada (Excepción)
- **Dado que** un usuario no ha iniciado sesión o su token de acceso ha expirado,
- **Cuando** intenta acceder a la ruta `/generar_excelCvSiom`,
- **Entonces** el sistema rechaza la petición por falta de credenciales de seguridad (`RN-GLO-001`),
- **Y** redirige al usuario a la pantalla de inicio de sesión con el mensaje de advertencia correspondiente (`MSG-FIJ-001`).

#### Escenario 3: Ejecución de Extracción sin Registros de Órdenes Disponibles (Control de Vacío)
- **Dado que** un usuario autenticado solicita la extracción de órdenes SIOM para un ámbito sin obras registradas,
- **Cuando** el modelo ejecuta la consulta y no retorna filas coincidentes,
- **Entonces** el sistema genera el archivo de salida con la cabecera correspondiente pero sin registros de datos,
- **Y** concluye la transmisión de forma limpia registrando la operación en la bitácora institucional (`MSG-FIJ-005`).
