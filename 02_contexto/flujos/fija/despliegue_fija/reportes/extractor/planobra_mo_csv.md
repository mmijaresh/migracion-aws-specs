---
title: "Flujo de Proceso - Generación de Dump Offline de Mano de Obra PlanObra (CSV)"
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
    - "HU-FIJ-085"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/cargaMo"
  permission_db_id: 28
  controller: "controllers/cf_carga_offline/C_carga_po.php"
  method: "cargaMo"
  view: "vf_carga_offline/v_carga_po.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Generación de Dump Offline de Mano de Obra PlanObra (CSV) (`/cargaMo`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGAMO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio:** `despliegue_fija` | **Categoría:** `reportes`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_carga_offline/C_carga_po.php` (`cargaMo()`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getExtracMO()`, `insert_log_carga()`)  
> **Vista de Origen:** `vf_carga_offline/v_carga_po.php`  
> **Permiso de Acceso:** Permiso de Catálogo `Extractor` [Permiso 28]  
> **Ruta Canónica:** `/cargaMo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-085`  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo establece la especificación técnica y funcional completa para el proceso de extracción masiva, consolidación y volcado físico del **Dump Offline de Mano de Obra PlanObra (CSV)** (`/cargaMo`). Este servicio automatizado permite procesar la totalidad de partidas de mano de obra ordinarias y paquetizadas asociadas a las órdenes de trabajo (PO de Mano de Obra) y obras de telecomunicaciones (`itemplan`) registradas en el sistema.

El motor de extracción ejecuta una consolidación relacional masiva de tres vías que unifica:
1. Partidas ordinarias de mano de obra (`planobra_po_detalle_mo`) asociadas a órdenes no paquetizadas.
2. Partidas paquetizadas tradicionales (`planobra_po_detalle_partida`) valorizadas con el tarifario de diseño técnico.
3. Partidas paquetizadas de nueva generación (`isPoPqt = 1`) valorizadas con tarifarios de precios especiales o tarifario estándar.

El resultado es persistido en el servidor en la ruta designada para transferencias offline (`PATH_FILE_UPLOAD_MO`) utilizando un archivo delimitado por tabulaciones (`\t`) con codificación estándar, registrando una bitácora de auditoría en la tabla transaccional de cargas offline con la identidad del operador y fecha exacta de ejecución.

### 1.2 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra [ID: 92] | Jefe de Obra EECC [ID: 91] | Validador PQT [ID: 51] | Gestor VR [ID: 78] | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción de Mano de Obra Offline** | **A** | **R** | C | C | **S** |
| **2. Validación de Sesión y Control de Accesos** | **I** | **I** | I | I | **A / R** |
| **3. Consolidación Relacional de Partidas (Unificación Triple)** | **I** | **I** | I | I | **A / R** |
| **4. Escritura Tabulada de Archivo y Registro de Bitácora** | **A** | **R** | I | I | **A / R** |

*Definición de Roles de Gobernanza:*
- **A (Accountable):** Responsable final de la integridad de los consolidados de mano de obra y de la auditoría de costos de obra.
- **R (Responsible):** Operador que dispara la generación del dump offline desde la consola de operaciones.
- **C (Consulted):** Perfiles técnicos y validadores consultados ante discrepancias de valorización o baremos de partidas.
- **I (Informed):** Destinatarios de las notificaciones operativas y usuarios de los archivos exportados.
- **S (Support):** Plataforma tecnológica que procesa la extracción relacional y asegura la persistencia en el servidor.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
1. **Autenticación Válida:** El usuario debe contar con una sesión activa en la plataforma corporativa con identificador de usuario válido en sesión (`idPersonaSession`).
2. **Autorización de Acceso:** El perfil del usuario debe poseer concedido el permiso de catálogo correspondiente al módulo extractor (`Extractor` [Permiso 28], dependiente del módulo padre `Reportes`).
3. **Existencia de Datos:** Deben existir órdenes de trabajo de mano de obra (`flg_tipo_area = 2`) con partidas valorizadas registradas en el repositorio.
4. **Espacio en Sistema de Archivos:** El servidor debe disponer de espacio suficiente y permisos de escritura en la ruta de almacenamiento configurada (`PATH_FILE_UPLOAD_MO`).

### 2.2 Catálogo Maestro de las 28 Estaciones de Red Fija
En el despliegue de infraestructura de Red Fija, las órdenes de trabajo y partidas de mano de obra se clasifican según las estaciones técnicas oficiales homologadas en el sistema:

| N° | Estación Técnica Oficial | Ámbito Operativo / Descripción Funcional |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería de detalle, validación de trazados de fibra óptica, cómputos métricos y planos de tendido. |
| 02 | `COAXIAL` | Tendido, empalme, balanceo y calibración de tramos de cable coaxial y amplificadores RF. |
| 03 | `OC COAXIAL` | Obras civiles exclusivas asociadas a la infraestructura coaxial (zanjas, cámaras y canalizaciones). |
| 04 | `FUENTE` | Instalación, conexión y mantenimiento de fuentes de poder respaldadas para amplificación de red. |
| 05 | `FO` | Tendido, empalme por fusión y reflectometría de cables troncales y de distribución de fibra óptica. |
| 06 | `OC FO` | Infraestructura civil para canalizaciones subterráneas de fibra óptica, tritubos y pozos de paso. |
| 07 | `ENERGIA` | Acometidas eléctricas, tableros de transferencia, bancos de baterías y respaldo de energía. |
| 08 | `MULTIPAR` | Mantenimiento y reordenamiento de pares de cobre en cables telefónicos multipares tradicionales. |
| 09 | `INST. TROBA` | Instalación física de nodos ópticos y gabinetes receptores de distribución de señales. |
| 10 | `INTEGRACION TROBA` | Puesta en servicio, configuración lógica y comisionamiento del nodo óptico con la cabecera. |
| 11 | `PIN` | Trabajos técnicos en Planta Interna: salas de equipos de centrales, repartidores principales y bastidores. |
| 12 | `PART. OPTICA` | Particiones y derivaciones ópticas de red para redistribución de capacidad en mallas de fibra. |
| 13 | `UM` | Última Milla: acometidas finales de servicio para conexión a clientes particulares o empresas. |
| 14 | `AT. CLIENTE` | Adecuaciones de infraestructura técnica requeridas para habilitación inmediata de servicios al cliente. |
| 15 | `FO_ALIM` | Despliegue de cables de fibra óptica en redes primarias de alimentación desde la central emisora. |
| 16 | `FO_DIST` | Tendido de redes secundarias de distribución óptica hacia cajas de dispersión y terminales de acceso. |
| 17 | `ODF` | Instalación, conectorización y peinado de paneles distribuidores ópticos en cabeceras y armarios. |
| 18 | `RETIRO_CABLE` | Desmontaje, retiro y disposición segura de tendidos en desuso o cables obsoletos en vía pública. |
| 19 | `RUTA FO` | Canalización y tendido aéreo o subterráneo de rutas troncales de fibra óptica interurbanas o zonales. |
| 20 | `LICENCIA` | Gestión integral de autorizaciones municipales, permisos distritales y servidumbres de paso. |
| 21 | `ADICIONALES_EXTRA` | Partidas de obra imprevistas o trabajos complementarios autorizados durante la ejecución. |
| 22 | `MANTENIMIENTO` | Reparación preventiva y correctiva sobre elementos degradados de la infraestructura de planta externa. |
| 23 | `RUTA COAX` | Construcción de rutas de distribución coaxial para expansión de cobertura barrial o distrital. |
| 24 | `TRANSPORTE` | Enlaces dedicados de alta capacidad para la red de transporte y agregación de tráfico metropolitano. |
| 25 | `POSTE` | Habilitación, plantado, aplomado y arriostrado de postes de hormigón o madera para soporte aéreo. |
| 26 | `INFRAESTRUCTURA` | Montaje de soportes metálicos, cámaras de inspección, canaletas y ferretería estructural pesada. |
| 27 | `SIN TAPA` | Detección, señalización y reposición prioritaria de buzones o cámaras subterráneas sin tapa protectora. |
| 28 | `TAPA DAÑADA` | Sustitución urgente y reparación civil de marcos y tapas de cámaras que presenten riesgo operativo. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Proceso de Generación y Persistencia del Archivo de Mano de Obra
La consola de operaciones offline (`vf_carga_offline/v_carga_po.php`) provee los mecanismos de control para la generación periódica y manual de los archivos consolidados:

1. **Invocación de Generación:** El operador habilitado dispara la acción de extracción a través de la interfaz operativa o mediante solicitud de proceso en segundo plano hacia la ruta `/cargaMo`.
2. **Validación de Identidad:** El servicio orquestador recupera la identidad del usuario activo desde el contexto de sesión.
3. **Consolidación de Datos:** El repositorio ejecuta la consulta relacional unificando partidas ordinarias y paquetizadas de mano de obra con sus correspondientes descripciones, baremos, costos y totales.
4. **Verificación de Volumen:** Si el conjunto resultante carece de registros, el sistema detiene el proceso y emite una notificación de control (`MSG-FIJ-001`).
5. **Creación del Archivo Tabulado:** Si existen registros, el servicio abre el archivo destino en la ruta configurada (`PATH_FILE_UPLOAD_MO`), escribe la línea de cabecera con las 12 columnas oficiales separadas por tabulaciones (`\t`), e itera sobre cada registro aplicando normalización de caracteres.
6. **Cierre y Auditoría:** Se cierra el descriptor del archivo en el servidor y se registra de inmediato un asiento de auditoría en la bitácora de transferencias offline, consignando el usuario ejecutor, la fecha y hora oficial, y la confirmación de estado exitoso.
7. **Respuesta Operativa:** El servicio retorna un acuse de recibo en formato estandarizado confirmando la generación satisfactoria del recurso.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph FASE_1 ["Fase 1: Disparo y Validación de Sesión"]
        A(["Inicio: Solicitud de Dump Offline de Mano de Obra"]) --> B["Verificar Sesión Activa e Identidad del Operador"]
        B --> C{"¿Operador con Sesión Válida?"}
        C -- "No: Sesión Inválida o Expirada" --> D["Rechazar Solicitud y Notificar Caducidad"]
        D --> E(["Fin: Operación Cancelada por Seguridad"])
        C -- "Sí: Sesión Activa Confirmada" --> F["Recuperar Credenciales del Operador"]
    end

    subgraph FASE_2 ["Fase 2: Extracción y Consolidación de Partidas"]
        F --> G["Consultar Repositorio Maestro de Órdenes de Trabajo y Partidas"]
        G --> H["Unificar Partidas Ordinarias y Paquetizadas de Mano de Obra"]
        H --> I{"¿Existen Registros de Mano de Obra Disponibles?"}
        I -- "No: Sin Registros" --> J["Interrumpir Generación y Notificar Ausencia de Datos"]
        J --> K(["Fin: Extracción Finalizada Sin Registros"])
    end

    subgraph FASE_3 ["Fase 3: Persistencia de Archivo y Registro de Auditoría"]
        I -- "Sí: Registros Consolidados" --> L["Abrir Archivo Destino en Almacenamiento Local"]
        L --> M["Escribir Cabecera Normalizada de 12 Columnas Delimitadas por Tabulación"]
        M --> N["Iterar y Formatear Registros con Baremos, Costos y Descripciones"]
        N --> O["Cerrar Descriptor de Archivo en Servidor"]
        O --> P["Registrar Bitácora de Auditoría de Cargas Offline"]
        P --> Q["Confirmar Finalización Conforme de la Extracción"]
        Q --> R(["Fin: Archivo Persistido y Registrado Exitosamente"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador de Red Fija
    participant Consola as Consola Web Operaciones
    participant Orquestador as Servicio Orquestador de Carga
    participant Repositorio as Repositorio Maestro de Datos
    participant ServidorArchivos as Sistema de Archivos del Servidor
    participant Auditoria as Registro de Auditoría y Bitácora

    Operador->>Consola: Solicita generación de dump de mano de obra (/cargaMo)
    Consola->>Orquestador: Transmite solicitud de extracción offline
    Note over Orquestador: Recupera identificador de usuario en sesión
    Orquestador->>Repositorio: Solicita consolidación de partidas de mano de obra ordinarias y paquetizadas
    Repositorio-->>Orquestador: Retorna conjunto consolidado de registros y valorizaciones

    alt Conjunto de Datos Vacío
        Orquestador-->>Consola: Retorna notificación de ausencia de datos (MSG-FIJ-001)
        Consola-->>Operador: Informa que no existen registros para procesar
    else Registros Encontrados Conforme
        Orquestador->>ServidorArchivos: Inicializa archivo en ruta configurada (PATH_FILE_UPLOAD_MO)
        Orquestador->>ServidorArchivos: Escribe cabecera de 12 columnas delimitadas por tabulación
        loop Para cada partida valorizada
            Orquestador->>ServidorArchivos: Escribe registro de datos formateado con normalización de caracteres
        end
        Orquestador->>ServidorArchivos: Cierra descriptor del archivo persistido
        Orquestador->>Auditoria: Registra asiento de auditoría con usuario y marca temporal
        Auditoria-->>Orquestador: Confirma persistencia de bitácora
        Orquestador-->>Consola: Retorna confirmación de proceso exitoso
        Consola-->>Operador: Notifica finalización conforme de la generación
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de Sesión
El proceso no requiere de formulario interactivo de filtros al ejecutarse como extracción consolidada global, pero depende estrictamente de las variables de contexto de sesión del operador:

| Parámetro | Contexto | Tipo de Dato | Obligatorio | Descripción de Negocio |
|---|---|:---:|:---:|---|
| `idPersonaSession` | Sesión Activa | Numérico | Sí | Identificador único del usuario autenticado que autoriza la auditoría. |
| `usernameSession` | Sesión Activa | Alfanumérico | Sí | Código de cuenta de usuario corporativo. |
| `descPerfilSession` | Sesión Activa | Texto | Sí | Denominación del rol de gobernanza del operador. |

### 5.2 Estructura Exacta de las 12 Columnas del Archivo Generado
El archivo generado se almacena en el servidor delimitado exclusivamente por tabulaciones (`\t`) y contiene la siguiente estructura de campos estandarizada:

| N° | Columna en Archivo | Atributo Origen | Tipo de Dato | Formato / Valores Permitidos | Descripción Funcional del Campo |
|:---:|:---|:---|:---:|:---:|:---|
| 01 | `ITEMPLAN` | `row->itemplan` | Alfanumérico | 13 caracteres | Código unívoco del expediente de obra de Red Fija. |
| 02 | `ESTADO ITEMPLAN` | `row->estadoPlanDesc` | Texto | Catálogo Oficial | Estado operativo de la obra (ej. En Obra, Pre Liquidada, Terminado). |
| 03 | `PO` | `row->codigo_po` | Alfanumérico | PO de Mano de Obra | Código identificador de la Orden de Trabajo de Mano de Obra. |
| 04 | `ESTADO PO` | `row->po_estado` | Texto | Catálogo Oficial | Estado de control de la PO (ej. Aprobada, Validada, Liquidada). |
| 05 | `AREA` | `row->area` | Texto | Alfanumérico | Descripción del área funcional asignada a la estación de trabajo. |
| 06 | `CODIGO PARTIDA` | `row->codigo_partida` | Alfanumérico | Código Baremo | Identificador formal de la partida de trabajo según catálogo maestro. |
| 07 | `PARTIDA` | `row->partidaDesc` | Texto | Variable | Denominación técnica y alcance de la actividad de mano de obra. |
| 08 | `TIPO PRECIO` | `row->descPrecio` | Texto | Variable | Esquema tarifario aplicable (Preciario de Diseño o Paquetizado). |
| 09 | `BAREMO` | `row->baremo` | Numérico | Decimal | Factor de rendimiento y esfuerzo técnico ponderado por partida. |
| 10 | `CANTIDAD` | `row->cantidad_final` | Numérico | Decimal | Volumen final de unidades ejecutadas y validadas en campo. |
| 11 | `COSTO` | `row->costo` | Numérico | Decimal (S/.) | Costo unitario homologado de la partida de mano de obra. |
| 12 | `TOTAL` | `row->monto_final` | Numérico | Decimal (S/.) | Importe total valorizado resultante del producto de cantidad por costo. |

### 5.3 Componentes de Interfaz de la Consola de Operaciones
La vista física de soporte (`vf_carga_offline/v_carga_po.php`) dispone de los siguientes componentes operativos:

| Componente | Tipo de Control | Identificador Selector | Propósito y Acción de Negocio |
|---|:---:|:---:|---|
| **Formulario de Cargas** | Formulario HTML | `#import_form` | Contenedor principal de acciones de carga y extracción offline. |
| **Control de Archivo** | Selector de Archivo | `#fileExcelTab2` | Carga de archivos complementarios para auditoría de partidas. |
| **Botón de Ejecución** | Botón de Acción | `#import` | Disparo del proceso de validación e ingesta/extracción. |
| **Modal de Notificaciones** | Ventana Emergente | `#modalAlerta` | Despliegue de avisos, confirmaciones y mensajes de estado del sistema. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Ausencia de Registros Coincidentes** | `MSG-FIJ-001` | `ERR_ZERO_ROWS` | Gestión de Operaciones e Infraestructura | Cancela la creación del archivo, aborta la escritura y retorna notificación de control. | "no hay data en la carga" |
| **Caducidad de Sesión de Usuario** | `MSG-FIJ-002` | `ERR_SESSION_TIMEOUT` | Seguridad Informática y Control de Accesos | Bloquea la invocación, cancela el procesamiento y redirige a la pantalla de acceso. | "Su sesión ha expirado. Por favor, ingrese sus credenciales nuevamente." |
| **Privilegios Insuficientes en Módulo** | `MSG-FIJ-003` | `ERR_UNAUTHORIZED_ROLE` | Auditoría y Gobernanza de Seguridad | Deniega la ejecución del reporte y retorna notificación de acceso restringido al recurso. | "No cuenta con los privilegios requeridos para procesar la extracción de Mano de Obra." |
| **Falla en Sistema de Archivos Persistido** | `MSG-FIJ-004` | `ERR_FILE_SYSTEM_WRITE` | Soporte Técnico y Arquitectura de Sistemas | Captura la excepción de apertura o escritura en disco, aborta la operación y notifica la incidencia. | "No se pudo generar el archivo de reporte en el servidor. Por favor, comuníquese con el equipo de soporte." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

A continuación se formalizan las reglas de negocio vinculadas a este proceso, con base en el catálogo oficial de reglas de negocio:

### 7.1 RN-FIJ-001: Integridad y Unicidad de Obras de Red Fija
- **Código:** `RN-FIJ-001`
- **Descripción:** Toda obra registrada en la plataforma de Red Fija debe poseer un identificador unívoco de 13 caracteres alfanuméricos (`itemplan`), con asociación mandatoria a una central telefónica, subproyecto y zonal geográfica.
- **Impacto en el Extractor:** La consolidación de mano de obra proyecta el código `itemplan` como primer campo mandatorio, garantizando la trazabilidad hacia la obra madre y su posterior auditoría.

### 7.2 RN-FIJ-004: Segregación Zonal y Territorial de Consultas
- **Código:** `RN-FIJ-004`
- **Descripción:** Las consultas y exportaciones de datos de infraestructura deben restringirse obligatoriamente a las zonales asignadas al operador en su contexto de sesión, garantizando que los supervisores zonales únicamente tengan visibilidad sobre obras de su jurisdicción técnica.
- **Impacto en el Extractor:** En entornos productivos y de desarrollo objetivo, el volcado respeta la segregación territorial de datos vinculada a las órdenes de trabajo autorizadas para el operador.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción Masiva y Persistencia del Dump Offline de Mano de Obra (CSV)
- **Propósito Operativo:** Proveer a los analistas de gestión de infraestructura, liquidación y auditoría de costos un mecanismo centralizado y desatendido para generar y persistir en el servidor el archivo maestro tabulado de partidas de mano de obra de Red Fija, consolidando órdenes ordinarias y paquetizadas con sus baremos, cantidades, costos y montos finales.
- **Criterios de Entrada:** Invocación del servicio mediante la ruta `/cargaMo` por parte de un operador autenticado con credenciales vigentes en sesión (`idPersonaSession`) y privilegios de acceso concedidos para el módulo extractor (`Extractor` [Permiso 28]).
- **Lógica de Decisión y Reglas de Negocio:**
  - Recuperar la identidad del usuario desde el contexto de sesión.
  - Ejecutar la consulta relacional unificando las tres vertientes de partidas de mano de obra (ordinarias de PO, paquetizadas de partidas y paquetizadas de nueva generación).
  - Evaluar el volumen de filas obtenido: si el conjunto contiene cero registros, lanzar la excepción de control y abortar la generación del archivo.
  - Si existen registros, crear el archivo físico en el servidor bajo la constante de destino `PATH_FILE_UPLOAD_MO`.
  - Escribir la línea de cabecera con los 12 títulos oficiales separados por el carácter de tabulación (`\t`).
  - Iterar sobre la colección de filas recuperadas, codificando los caracteres especiales y escribiendo cada registro con sus 12 campos tabulados.
  - Cerrar el flujo de archivo y registrar inmediatamente una fila en la tabla de auditoría `log_carga_offline` con el identificador del usuario, la fecha y hora oficial (`fechaActual()`) y el comentario de auditoría correspondiente.
  - Retornar la respuesta JSON confirmando el éxito de la operación.
- **Resultado y Efecto de Negocio:** El servidor almacena un archivo tabulado íntegro y auditable listo para su consumo por procesos downstream de liquidación y reportería gerencial, con trazabilidad completa del operador que ordenó la generación.
- 📌 *Traza Legacy de Verificación:* Endpoint canónico `/cargaMo` mapeado al método `cargaMo()` en el controlador `controllers/cf_carga_offline/C_carga_po.php`, con invocación a `getExtracMO()` e `insert_log_carga()` en el modelo `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
El archivo persistido a través de esta capacidad constituye el insumo fundamental para:
1. **Auditoría de Costos de Mano de Obra:** Las áreas de control financiero concilian los montos finales valorizados (`TOTAL`) frente a los presupuestos aprobados por obra.
2. **Liquidación de Órdenes de Trabajo:** Los analistas de liquidación contrastan las cantidades finales ejecutadas en campo (`CANTIDAD`) contra los baremos técnicos autorizados (`BAREMO`).
3. **Alimentación de Motores Analíticos y BI:** Los archivos tabulados generados periódicamente son consumidos por procesos de extracción para alimentar tableros de control de gestión operativa.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Persistencia Exitosa del Archivo de Mano de Obra
- **Dado que** un Gestor de Obra o analista autorizado cuenta con sesión activa en el sistema y posee los permisos correspondientes,
- **Y** existen órdenes de trabajo de mano de obra con partidas registradas en el repositorio,
- **Cuando** se dispara la ejecución de la extracción accediendo a la ruta canónica `/cargaMo`,
- **Entonces** el sistema consulta el repositorio y consolida las partidas ordinarias y paquetizadas,
- **Y** crea el archivo en el servidor bajo la ruta oficial configurada,
- **Y** escribe la cabecera con los 12 nombres de columna normalizados desde `ITEMPLAN` hasta `TOTAL`,
- **Y** vuelca secuencialmente cada registro formateando los baremos, costos y totales con delimitación por tabulación,
- **Y** registra el asiento de auditoría en la tabla de control offline consignando la identidad del operador y fecha oficial,
- **Y** retorna una confirmación de proceso exitoso.

#### Escenario 2: Notificación y Control ante Inexistencia de Datos de Mano de Obra
- **Dado que** un operador autorizado ejecuta la solicitud de generación del dump offline,
- **Pero** el repositorio de datos no contiene partidas de mano de obra que cumplan los criterios de extracción,
- **Cuando** el servicio orquestador evalúa el conjunto de datos obtenido,
- **Entonces** detecta que el número de registros es igual a cero,
- **Y** no crea ni sobrescribe el archivo en el servidor,
- **Y** emite la respuesta de control con el mensaje formal `no hay data en la carga` (`MSG-FIJ-001`).
