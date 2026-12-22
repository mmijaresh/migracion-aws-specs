---
flow_id: "FL-FIJ-RT-GETCOTIZACIONPINSISEGO"
name: "Flujo Oficial de Bandeja Cotización PIN - SISEGO"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "planta_interna"
application: "HubLean / Plan Obra 2.0"
version: "1.0.0"
status: "APROBADO"
parent_flow: "planta_interna.md"
related_flows:
  - "bandeja_cotizacion_pin.md"
  - "bandeja_aprobacion_interna_pin.md"
  - "../cotizacion/sisegos.md"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-295"
    - "HU-FIJ-296"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/getCotizacionPinSisego"
  permission_db_id: 329
  permission_parent_id: 54
  permission_name: "Cotización PIN - SISEGO"
  legacy_model: "mf_plantaInterna/m_cotizacion_pin_sisego"
  legacy_controller: "controllers/cf_plantaInterna/C_cotizacion_pin_sisego.php"
  external_origin: "Web Smart (Trama de Solicitud de Cotización Sisego PIN)"
rbac:
  authorized_profiles:
    - id: 110
      name: "DESPLIEGUE_REDES_GESTOR"
      role: "Gestor de Redes (TDP)"
    - id: 119
      name: "DESPLIEGUE_REDES_JEFE"
      role: "Jefatura de Despliegue (TDP)"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
      role: "Gestor Territorial (TDP)"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
      role: "Soporte de Ingeniería (TDP)"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
      role: "Jefatura de Ingeniería (TDP)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Super-Usuario (TDP)"
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
      role: "Empresa Colaboradora (EECC) - Consulta y Trazabilidad"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
last_updated: "2026-12-16"
---

# Flujo Oficial de Bandeja Cotización PIN - SISEGO (`/getCotizacionPinSisego`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETCOTIZACIONPINSISEGO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `planta_interna` (`despliegue_fija`)  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Plataforma Externa de Origen:** `Web Smart` (Recepción de tramas de solicitudes de cotización Sisego PIN)  
> **Flujo Macro Maestro:** [planta_interna.md](planta_interna.md)  
> **Flujos Relacionados:** [bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md) | [bandeja_aprobacion_interna_pin.md](bandeja_aprobacion_interna_pin.md) | [sisegos.md](../cotizacion/sisegos.md)  
> **Ruta Oficial del Módulo:** `/getCotizacionPinSisego`  
> **Permiso Oficial RBAC:** `ID 329` — **Cotización PIN - SISEGO** (Padre: `ID 54` — *Planta Interna (PIN)*, [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Naturaleza Operativa:** Módulo **exclusivamente de consulta y trazabilidad (Solo Lectura)**  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-295`, `HU-FIJ-296`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-013](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `APROBADO` (Especificación funcional extraída de pruebas reales y catálogos oficiales SSOT)

> [!NOTE]
> **Desambiguación Arquitectural (PIN vs. Cotización Individual):**  
> Este documento especifica exclusivamente el módulo **Cotización PIN - SISEGO** (`/getCotizacionPinSisego`, Permiso DB `329`, Padre `54` — Planta Interna), de naturaleza **estrictamente de consulta**. No debe confundirse con el módulo de gestión general **Bandeja de Cotización Individual de Sisegos** (`/getBandejaCotizacionIndividual`, Permiso DB `182`, Padre `230` — Cotización) documentado en [bandeja_cotizacion_pin_sisego.md](../cotizacion/bandeja_cotizacion_pin_sisego.md).

---

## 1. Identificación, Objetivo y Gobernanza RBAC

### 1.1 Actores y Alcance Operativo del Módulo

La **Bandeja Cotización PIN - SISEGO** (`/getCotizacionPinSisego`) es un módulo **exclusivamente de consulta y trazabilidad** para monitorear el estado de avance y los parámetros técnicos de las solicitudes de cotización de **Sisegos de Planta Interna (PIN)** remitidas desde la plataforma externa **Web Smart**.

**Restricción Estructural de Solo Lectura:** Desde esta pantalla **no se permite cotizar, aprobar ni rechazar** solicitudes. La formulación económica se realiza en el módulo de detalle del plan de obra una vez generado el `ITEMPLAN`, y los dictámenes de aprobación/rechazo corresponden a las bandejas operativas de aprobación.

Participan dos actores con acceso dual de consulta:

1. **Gestor de Integratel (TDP):**
   * Realiza monitoreo transversal, seguimiento y auditoría técnica sobre el universo de solicitudes de cotización PIN provenientes de **Web Smart** a nivel nacional o multizonal.
   * Verifica la recepción de tramas (`CODIGO` `CL-XXXXXX` y `SISEGO`), comprueba si la solicitud ya cuenta con `ITEMPLAN` generado, audita el envío de cotizaciones (manuales o vía `ROBOT COTIZACION`) e inspecciona los datos técnicos de cliente en el modal `DATA COTIZACIÓN`.
2. **Empresa Colaboradora (EECC):**
   * Consulta y da seguimiento al estado de las cotizaciones de Sisegos de Planta Interna asignadas a su contrata y revisa el detalle técnico enviado desde **Web Smart** (`DATA COTIZACIÓN`) para preparar o auditar sus requerimientos técnicos en campo/central.
   * **Aislamiento de Seguridad:** En sesión de contratista, la consulta debe respetar el ámbito de su Empresa Colaboradora (`eeccSession`) sin exponer carteras de otras contratistas ni habilitar acciones de modificación o dictamen.

### 1.2 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme al catálogo maestro [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md) y la validación funcional de acceso dual, el acceso a `/getCotizacionPinSisego` exige el **Permiso DB `329` (`Cotización PIN - SISEGO`, Padre `54` — Planta Interna)**:

| ID Perfil | Nombre Oficial del Perfil Técnico | Actor / Área Funcional | Scope JWT Target | Atribuciones en la Bandeja (Solo Lectura) |
| :---: | :--- | :--- | :---: | :--- |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Gestor de Integratel (TDP) | `fija:pin:sisego:read` | Consulta nacional/zonal, exportación y auditoría del modal `DATA COTIZACIÓN`. |
| `119` | **`DESPLIEGUE_REDES_JEFE`** | Jefatura de Despliegue (TDP) | `fija:pin:sisego:read` | Supervisión ejecutiva de cartera de cotizaciones PIN - Sisego y exportación. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Gestor Territorial (TDP) | `fija:pin:sisego:read` | Monitoreo operativo de solicitudes recibidas desde Web Smart y control de avance. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Soporte de Ingeniería (TDP) | `fija:pin:sisego:read` | Auditoría técnica de tramas, verificación de códigos `CL`/`SISEGO` y soporte operativo. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Jefatura de Ingeniería (TDP) | `fija:pin:sisego:read` | Seguimiento gerencial de tiempos entre recepción de trama y envío de cotización. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte de Despliegue (TDP) | `fija:pin:sisego:read` | Soporte transversal de flujo, consulta de estados y trazabilidad de solicitudes. |
| `149` | **`TI_SOPORTE`** | Soporte TI / Auditoría (TDP) | `fija:admin:soporte` | Auditoría técnica integral y verificación de recepción de datos desde Web Smart. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresa Colaboradora (EECC) | `fija:eecc:sisego:read` | Consulta de solicitudes PIN - Sisego asignadas a su contrata y visualización de `DATA COTIZACIÓN`. |

> [!IMPORTANT]
> **Gobernanza de Acceso Dual (TDP + EECC):**  
> En el catálogo legacy de permisos (`329`) figuran inicialmente los 7 perfiles internos de Integratel (TDP). Conforme a las pruebas funcionales reales y al diseño objetivo, el módulo contempla acceso dual de **solo lectura** habilitando tanto a los **Gestores de Integratel (TDP)** como a las **Empresas Colaboradoras (EECC)**, manteniendo prohibida cualquier mutación de estado, cotización directa, aprobación o rechazo desde esta vista.

### 1.3 Matriz de Gobernanza RACI

| Actividad en el Módulo | Gestor Integratel (TDP) | Empresa Colaboradora (EECC) | HubLean Core | Plataforma Web Smart |
| :--- | :---: | :---: | :---: | :---: |
| **Envío de trama de solicitud (`CL` + `SISEGO` + datos técnicos)** | I | I | **R** (Ingesta) | **A / R** (Origen) |
| **Consulta y filtrado multicriterio en `/getCotizacionPinSisego`** | **A / R** | **R** (Solo su EECC) | **R** (Consulta) | I |
| **Inspección de parámetros técnicos (`DATA COTIZACIÓN`)** | **R** | **R** | **R** (Solo lectura) | I |
| **Exportación tabular (`Excel` / `CSV` / Impresión)** | **R** | **R** | **R** (Genera archivo) | I |

### 1.4 Objetivo y Origen de Datos (Integración Web Smart)

El objetivo principal es monitorear y auditar las solicitudes de cotización de **Sisegos de Planta Interna (PIN)** recibidas desde la trama de la plataforma externa **Web Smart**, verificando de manera consolidada:

1. El código de cotización comercial **`CODIGO`** (`CL-` + 6 dígitos, ej. `CL-214265`).
2. El código **`SISEGO`** generado en Web Smart (ej. `2023-06-290505-1`).
3. El **`ITEMPLAN`** asociado en PlanObra (si ya fue creado) y los datos de ubicación técnica (`MDF`, `DISTRITO`, `SUBPROYECTO`).
4. La evolución de estado del flujo de cotización y los metadatos técnicos remitidos por **Web Smart** en el modal **`DATA COTIZACIÓN`**.

### 1.5 Comportamiento según Estado del Registro

La disponibilidad de campos en la grilla varía de manera determinística según el momento del ciclo de vida en que se encuentre la solicitud:

* **Pendiente de Cotización (`PDT COTIZACIÓN`):**
  * El registro nace a partir de la recepción de la trama desde **Web Smart** contando únicamente con su código **`CL`** (`CODIGO`), su código **`SISEGO`**, datos geográficos/técnicos de la trama y `FECHA CREACIÓN`.
  * En esta etapa **aún no existe un `ITEMPLAN` asociado** (la celda `ITEMPLAN` se visualiza vacía), y tampoco existen datos en `FECHA ENVÍO COTIZACIÓN` ni en `USUARIO COTIZACIÓN`.
* **Pendiente de Aprobación (`PDT APROBACIÓN`), Aprobado (`APROBADO`) y Rechazado (`RECHAZADO`):**
  * Una vez que la solicitud nace formalmente con su **`ITEMPLAN`** en PlanObra y se ejecuta la cotización dentro del módulo de detalle del plan de obra (`/detalleIP`), la bandeja refleja automáticamente:
    * El identificador **`ITEMPLAN`** generado (ej. `23-7719683938`).
    * La **`FECHA ENVÍO COTIZACIÓN`**.
    * El **`USUARIO COTIZACIÓN`** responsable del envío (usuario operador o proceso automático **`ROBOT COTIZACION`**).
    * El **`ESTADO`** actualizado del flujo (`PDT APROBACIÓN`, `APROBADO` o `RECHAZADO`).

---

## 2. Filtros Superiores de Búsqueda y Controles de Grilla

### 2.1 Panel de Filtros Superiores

La cabecera de `/getCotizacionPinSisego` presenta **4 filtros de búsqueda** y **1 botón ejecutor**:

| Filtro / Control | Tipo de Control UI | Valores y Origen de Datos | Regla Funcional y Comportamiento |
| :--- | :--- | :--- | :--- |
| **SUB PROYECTO** | Menú desplegable (`select`) | **Lista cerrada exclusivamente de 3 opciones:** `EMPRESAS`, `NEGOCIO`, `MAYORISTA`. | Filtra las solicitudes según el segmento comercial del subproyecto PIN. No admite valores fuera de estas 3 categorías. |
| **SITUACIÓN** | Menú desplegable (`select`) | Opciones de gestión de cotización: `PDT COTIZACIÓN`, `PDT APROBACIÓN`. | Delimita las solicitudes según su situación operativa pendiente en el flujo de cotización. |
| **EECC** | Menú desplegable con buscador (`select2`) | Catálogo de Empresas Colaboradoras activas de Planta Fija (ej. `AP WIRELESS`, `CAMPERU`, `COBRA`, `COMFICA`, `DOMINION`, `EZENTIS`, `LARI`, `LITEYCA`, etc.). | Filtra los registros asignados a una contrata específica. Para perfiles EECC se restringe a la empresa del usuario autenticado. |
| **JEFATURA** | Menú desplegable con buscador (`select2`) | Catálogo de jefaturas territoriales (ej. `AREQUIPA`, `HUANUCO`, `ICA`, `IQUITOS`, `LIMA`, `PIURA`). | Acota los resultados según la demarcación territorial del nodo/MDF asociado. |
| **CONSULTAR** | Botón de acción principal | Disparador de consulta asíncrona. | Ejecuta la consulta al backend aplicando la combinación de filtros seleccionados y actualiza la grilla principal. |

### 2.2 Controles Utilitarios de la Grilla

Sobre la tabla principal se disponen los siguientes controles interactivos estándar de consulta y exportación:

* **Buscador Rápido Interno (`"Buscar registros..."`):** Campo de texto reactivo que realiza filtrado dinámico en tiempo real sobre las columnas visibles de la grilla (por `CODIGO`, `ITEMPLAN`, `SISEGO`, `MDF`, `DISTRITO`, `USUARIO COTIZACIÓN`, etc.).
* **Selector de Paginación Configurable:** Inicializado por defecto en **`15 Registros`** por página, ampliable a **`30`**, **`45`** o **`Todo`**, con navegación paginada y contador de registros visibles.
* **Botón Imprimir:** Genera una vista optimizada para impresión con los registros filtrados activos.
* **Botón Pantalla Completa (Full Screen):** Expande la grilla para facilitar la inspección horizontal de las 13 columnas.
* **Exportación / Descarga Tabular:** Permite descargar el conjunto de resultados consultados en formatos **`Excel (.xlsx)`** y **`CSV (.csv)`** manteniendo integridad de cabeceras y valores.

---

## 3. Estructura de la Grilla Principal (13 Columnas)

La tabla principal de `/getCotizacionPinSisego` presenta exactamente **13 columnas** de solo lectura (con una única acción de inspección en la columna 1):

| N° | Cabecera Oficial | Tipo de Dato | Ejemplo Real / Formato | Descripción Funcional y Regla de Presentación |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **ACCIÓN** | Componente UI / Botón | Ícono de tablero / documento | Botón único interactivo por fila. Al pulsarlo despliega la ventana modal de solo lectura **`DATA COTIZACIÓN`** con los parámetros técnicos recibidos de Web Smart. |
| **2** | **CODIGO** | Alfanumérico (`CL-` + 6 dígitos) | `CL-214265`, `CL-169491` | Código identificador único de la solicitud de cotización enviado desde **Web Smart**. Siempre presente desde la ingesta inicial. |
| **3** | **ITEMPLAN** | Alfanumérico (o vacío) | `23-7719683938` | Código identificador de la obra asociada en PlanObra. **Puede figurar vacío** cuando el registro se encuentra en estado `PDT COTIZACIÓN` (aún sin obra generada). |
| **4** | **SUBPROYECTO** | Texto | `JUMPER OPTICO EMPRESAS PIN` | Denominación del subproyecto técnico/comercial de Planta Interna asociado a la solicitud. |
| **5** | **SISEGO** | Alfanumérico | `2023-06-290505-1` | Código identificador del proyecto/estudio Sisego generado en **Web Smart**. |
| **6** | **MDF** | Código técnico | `AR48`, `LN02`, `SU01` | Código de la central telefónica o nodo técnico asociado al requerimiento PIN. |
| **7** | **DISTRITO** | Texto | `AREQUIPA`, `LINCE`, `SANTIAGO DE SURCO` | Distrito geográfico de ubicación del nodo o cliente corporativo. |
| **8** | **TIPO SISEGO** | Texto (opcional) | `ESTUDIO DE PLANTA INTERNA`, `PRINCIPAL`, `RESPALDO` | Tipificación del estudio o proyecto Sisego remitida en la trama de Web Smart. En algunos registros puede llegar vacío. |
| **9** | **CLASIFICACIÓN** | Texto | `Estudio Especial Gris`, `Estudio Especial One`, `Estudio de Campo`, `Traslado Interno` | Categoría técnica de la solicitud de cotización PIN. |
| **10** | **FECHA CREACION.** *(TO-BE: `FECHA CREACIÓN`)* | Fecha y Hora | `YYYY-MM-DD HH:MM:SS` (ej. `2022-08-11 11:48:11`) | Marca temporal de recepción y creación de la solicitud en PlanObra tras la llegada de la trama de Web Smart. |
| **11** | **FECHA ENVIO COTIZACIÓN** | Fecha y Hora (opcional) | `YYYY-MM-DD HH:MM:SS` (ej. `2022-08-16 09:18:09`) | Marca temporal en que se remitió la cotización desde el módulo de detalle del ItemPlan. Vacío en `PDT COTIZACIÓN` y opcionalmente vacío en `RECHAZADO` sin envío previo. |
| **12** | **USUARIO ENVIO COTIZACIÓN** | Texto (opcional) | Usuario operador (ej. `LUIS ROJAS`) o `ROBOT COTIZACION` | Nombre del usuario o proceso automatizado (`ROBOT COTIZACION`) que registró el envío de la cotización. Vacío en `PDT COTIZACIÓN` y opcionalmente vacío en `RECHAZADO` sin envío previo. |
| **13** | **ESTADO** | Estado / Etiqueta | `PDT COTIZACIÓN`, `PDT APROBACION`, `APROBADO`, `RECHAZADO` | Estado actual del flujo de cotización del Sisego de Planta Interna. |

---

## 4. Modal de Detalle "DATA COTIZACIÓN" (Solo Lectura)

Al hacer clic en el botón de la columna **`ACCIÓN`** (ícono de tablero/documento) de cualquier fila de la grilla, el sistema despliega una ventana modal informativa **estrictamente de solo lectura** titulada **`DATA COTIZACIÓN`**.

Esta ventana expone de forma estructurada los **14 parámetros técnicos** recibidos en la trama de origen desde **Web Smart** (6 campos en columna izquierda, 6 campos en columna derecha y 2 bloques inferiores de ancho completo):

| N° | Campo en Modal `DATA COTIZACIÓN` | Tipo de Dato | Ejemplo Real / Valores | Descripción Técnica (Origen Web Smart) |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **ACCESO CLIENTE** | Texto | `Canalizado`, `Aereo`, `Subterraneo` | Modalidad física de acometida o acceso hacia el predio del cliente. |
| **2** | **TENDIDO EXTERNO** | Texto / Indicador | `Mixto`, `SI`, `NO` | Modalidad o indicador de tendido externo complementario. |
| **3** | **DEPARTAMENTO** | Texto | `Arequipa`, `Lima` | Departamento geográfico donde se ubica la instalación solicitada. |
| **4** | **DISTRITO** | Texto | `Arequipa`, `Lince` | Distrito geográfico de destino de la solicitud Sisego. |
| **5** | **INTERIOR** | Alfanumérico | `213`, `-` | Número de interior, oficina o local dentro del predio (muestra `-` si llega vacío). |
| **6** | **LONGITUD** | Decimal (Coordenada) | `-71.5372265` | Coordenada geográfica de longitud remitida en la trama comercial. |
| **7** | **NRO PISOS** | Numérico | `8`, `-` | Cantidad total de pisos del edificio o predio (muestra `-` si llega vacío). |
| **8** | **TIPO CLIENTE** | Texto | `Edificio Monocliente` | Tipificación o segmento arquitectónico del cliente corporativo. |
| **9** | **PROVINCIA** | Texto | `Arequipa`, `Lima` | Provincia geográfica correspondiente al punto de instalación. |
| **10** | **PISO** | Alfanumérico | `-`, `3` | Piso específico donde se ubica el cliente o nodo dentro del edificio (muestra `-` si llega vacío). |
| **11** | **LATITUD** | Decimal (Coordenada) | `-16.4010052` | Coordenada geográfica de latitud remitida en la trama comercial. |
| **12** | **NOMBRE ESTUDIO** | Texto | `ESTUDIO PLANTA INTERNA` | Denominación formal del estudio técnico asociado al Sisego. |
| **13** | **DESCRIPCIÓN** *(Comentario técnico)* | Texto largo (Multilínea) | `alta de L2L remoto - AREQUIPA... CABLEADOS DESDE ODF HASTA EQUIPO METRO` | Detalle y especificaciones técnicas remitidas desde **Web Smart** sobre requerimientos de enlaces, equipos, gabinetes, puertos, espacio o fibra. |
| **14** | **DIRECCIÓN** | Texto largo | `Calle Álvarez Thomas 213, Arequipa, Peru` | Dirección postal completa del punto de instalación o nodo técnico (con decodificación UTF-8 estricta en TO-BE para evitar mojibake). |

* **Comportamiento de Cierre:** En el sistema legado el cierre ocurre por clic en backdrop o tecla `ESC`; en el modelo TO-BE se formaliza además un botón explícito de cierre (`Cerrar` / ícono `X`) sin botones de edición, guardado ni cambio de estado, retornando a la grilla principal sin alterar los filtros ni la página activa.

---

## 5. Diagramas del Proceso (Mermaid Nativo)

### 5.1 Diagrama de Flujo Operativo de Consulta y Trazabilidad

```mermaid
flowchart TD
    subgraph S1 ["1. Origen Externo y Ciclo de Vida de la Solicitud"]
        WS(["🟢 Web Smart: Envío de Trama Sisego PIN"]) --> Ingesta["Ingesta en PlanObra: CODIGO CL-XXXXXX + SISEGO + 14 Datos Técnicos"]
        Ingesta --> StPdtCot["Estado inicial: PDT COTIZACIÓN (Sin ITEMPLAN asociado)"]
        StPdtCot --> FlujoExt["Flujo externo: Generación de ITEMPLAN y cotización en Detalle IP"]
        FlujoExt --> StAvance["Actualización de estado: PDT APROBACIÓN / APROBADO / RECHAZADO (Con ITEMPLAN, Fecha Envío y Usuario o ROBOT COTIZACION)"]
    end

    subgraph S2 ["2. Acceso Dual y Consulta Multicriterio (/getCotizacionPinSisego)"]
        Start(["🟢 Usuario accede a /getCotizacionPinSisego"]) --> Auth{"¿Sesión activa y Permiso DB 329 (Gestor TDP o EECC)?"}
        Auth -- "No" --> Deny["🔴 Bloqueo de Acceso: MSG-FIJ-9211"]
        Auth -- "Sí" --> ScopeEECC{"¿Usuario pertenece a EECC?"}
        ScopeEECC -- "Sí" --> LockEECC["Restringir universo de consulta a EECC en sesión"]
        ScopeEECC -- "No (Gestor TDP)" --> AllScope["Habilitar consulta multizonal / todas las EECC"]
        LockEECC --> Filters["Seleccionar filtros: SUB PROYECTO (EMPRESAS/NEGOCIO/MAYORISTA), SITUACIÓN (PDT COTIZACIÓN/PDT APROBACIÓN), EECC, JEFATURA"]
        AllScope --> Filters
        Filters --> ClickConsultar["Accionar botón CONSULTAR"]
        ClickConsultar --> HasData{"¿Existen registros coincidentes?"}
        HasData -- "No" --> EmptyMsg["Mostrar aviso informativo: MSG-FIJ-9212"]
        HasData -- "Sí" --> RenderGrid["Desplegar grilla de 13 columnas (15 registros por defecto)"]
    end

    subgraph S3 ["3. Interacciones de Solo Lectura en la Grilla"]
        RenderGrid --> UserAct{"¿Acción del usuario en grilla?"}
        UserAct -- "Filtrar o Paginar" --> QuickTools["Buscador 'Buscar registros...' o Paginador (15, 30, 45, Todo)"]
        QuickTools --> RenderGrid
        UserAct -- "Exportar o Imprimir" --> ExportTools["Imprimir, Pantalla Completa o Descargar Excel (.xlsx) / CSV (.csv)"]
        ExportTools --> RenderGrid
        UserAct -- "Clic en ACCIÓN" --> OpenModal["Abrir modal solo lectura 'DATA COTIZACIÓN' (14 campos técnicos Web Smart)"]
        OpenModal --> CloseModal["Cerrar modal y retornar a grilla sin mutaciones"]
        CloseModal --> Fin(["🔴 Fin: Consulta y Trazabilidad Completada"])
    end

    StPdtCot -. "Disponible para consulta" .-> ClickConsultar
    StAvance -. "Disponible para consulta" .-> ClickConsultar
```

### 5.2 Diagrama de Secuencia E2E (Integración Web Smart y Consulta Solo Lectura)

```mermaid
sequenceDiagram
    autonumber
    participant WS as Plataforma Web Smart
    participant Core as HubLean Backend (/getCotizacionPinSisego)
    participant DB as Base de Datos (PlanObra / Cotización PIN Sisego)
    actor User as Gestor TDP / Empresa Colaboradora (EECC)
    participant UI as Consola Web (/getCotizacionPinSisego)

    Note over WS,DB: 1. Ingesta asíncrona previa desde plataforma externa
    WS->>Core: Envía trama de solicitud Sisego PIN (CODIGO CL-XXXXXX, SISEGO, 14 parámetros técnicos)
    Core->>DB: Persiste solicitud en estado PDT COTIZACIÓN (ITEMPLAN nulo)

    Note over User,UI: 2. Acceso autenticado y consulta filtrada (Solo Lectura)
    User->>UI: Ingresa a /getCotizacionPinSisego
    UI->>Core: Valida sesión JWT y Permiso DB 329 (Padre 54 - PIN)
    Core-->>UI: Autorización concedida + catálogos de filtros (3 Subproyectos, 2 Situaciones, EECC, Jefaturas)
    User->>UI: Selecciona filtros (ej. SUB PROYECTO = EMPRESAS, SITUACIÓN = PDT COTIZACIÓN) y pulsa CONSULTAR
    UI->>Core: Consulta solicitudes PIN Sisego aplicando filtros y ámbito EECC si corresponde
    Core->>DB: SELECT solicitudes + cruce opcional con planobra (LEFT JOIN por ITEMPLAN)
    DB-->>Core: Retorna registros (con o sin ITEMPLAN según estado)
    Core-->>UI: Devuelve dataset paginado (15 registros por defecto)
    UI-->>User: Renderiza grilla de 13 columnas y controles utilitarios

    Note over User,UI: 3. Inspección técnica en modal DATA COTIZACIÓN
    User->>UI: Clic en botón de columna ACCIÓN sobre registro CL-214265
    UI->>Core: Solicita detalle técnico de trama para código CL-214265
    Core->>DB: Consulta los 14 atributos técnicos recibidos de Web Smart
    DB-->>Core: Retorna ficha técnica completa (Acceso, Tendido, Ubigeo, Coordenadas, Comentario, Dirección)
    Core-->>UI: 200 OK (DataCotizacionDto - Solo Lectura)
    UI-->>User: Despliega modal DATA COTIZACIÓN
    User->>UI: Cierra modal y retorna a la grilla sin alterar filtros ni datos
```

---

## 6. Reglas de Negocio, Estados y Catálogo de Mensajes

### 6.1 Reglas de Negocio Vinculadas (SSOT)

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Inmutabilidad de Identificadores y Control de Acceso RBAC):** El acceso al módulo requiere sesión activa y Permiso DB `329` (`Cotización PIN - SISEGO`, Padre `54`). Los identificadores `CODIGO` (`CL-XXXXXX`), `SISEGO` e `ITEMPLAN` son estrictamente inmutables y de solo lectura.
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Autenticación, Autorización y Naturaleza de Solo Lectura):** El módulo habilita acceso dual (Gestor TDP y EECC) estrictamente para consulta y auditoría; queda prohibido exponer acciones de cotización directa, edición de montos, aprobación o rechazo desde `/getCotizacionPinSisego`.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Validación de Itemplan y Estado Operativo):** Un registro en estado `PDT COTIZACIÓN` es válido sin `ITEMPLAN` asociado porque proviene directamente de la trama de **Web Smart**. En estados `PDT APROBACIÓN`, `APROBADO` o `RECHAZADO`, el registro refleja el `ITEMPLAN` generado, la fecha de envío y el usuario o `ROBOT COTIZACION` responsable.
* **[RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md) (Tipología de Planta Interna PIN):** Los registros gestionados en esta consola corresponden exclusivamente a solicitudes de Sisegos de Planta Interna (PIN) adscritas a los tres subproyectos comerciales habilitados (`EMPRESAS`, `NEGOCIO`, `MAYORISTA`).
* **[RN-FIJ-013](../../../../../01_glosario/reglas_negocio/fija.md) (Integridad de Trama Web Smart):** Los 14 campos exhibidos en el modal `DATA COTIZACIÓN` reflejan fielmente la información técnica enviada por **Web Smart** (acceso cliente, tendido externo, ubicación geográfica, interior, piso, coordenadas, número de pisos, tipo cliente, nombre de estudio, descripción técnica y dirección con codificación UTF-8).
* **[RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md) (Aislamiento por Empresa Colaboradora):** Cuando el usuario autenticado corresponde a una Empresa Colaboradora (EECC), el backend filtra obligatoriamente las solicitudes pertenecientes a su contrata (`eeccSession`).

### 6.2 Matriz de Estados Visualizados en la Bandeja (Origen Externo)

| Estado en Columna `ESTADO` | ¿Tiene `ITEMPLAN`? | `FECHA ENVÍO COTIZACIÓN` y `USUARIO COTIZACIÓN` | Origen del Cambio de Estado |
| :--- | :---: | :---: | :--- |
| **`PDT COTIZACIÓN`** | No (vacío) | Vacíos | Recepción inicial de trama desde **Web Smart** (`CODIGO` `CL-XXXXXX` + `SISEGO`). |
| **`PDT APROBACIÓN`** | Sí | Poblados (Usuario o `ROBOT COTIZACION`) | Generación de `ITEMPLAN` y envío de cotización desde el módulo de detalle del plan de obra. |
| **`APROBADO`** | Sí | Poblados (Usuario o `ROBOT COTIZACION`) | Dictamen aprobatorio emitido en las bandejas de aprobación de Planta Interna. |
| **`RECHAZADO`** | Sí | Opcionales (pueden figurar vacíos si el rechazo fue previo al envío de cotización) | Dictamen de rechazo registrado en el flujo de evaluación de cotización. |

### 6.3 Catálogo SSOT de Mensajes y Excepciones Operativas

| Código Formal SSOT | Severidad | Contexto de Activación | Comportamiento del Sistema | Mensaje Literal en Pantalla |
| :--- | :---: | :--- | :--- | :--- |
| `MSG-FIJ-9210` | Seguridad | Expiración del token JWT o sesión inactiva al consultar o abrir el modal. | Interrumpe la consulta y redirige a la pantalla de autenticación. | *"Su sesión ha caducado. Ingrese nuevamente para consultar la bandeja."* |
| `MSG-FIJ-9211` | Seguridad | Usuario autenticado sin Permiso DB `329` (`Cotización PIN - SISEGO`). | Deniega el renderizado de la vista y bloquea el endpoint con HTTP `403`. | *"Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO."* |
| `MSG-FIJ-9212` | Informativo | Ejecución de `CONSULTAR` sin coincidencias para la combinación de filtros ingresada. | Limpia el cuerpo de la tabla y despliega estado vacío informativo. | *"No se encontraron cotizaciones PIN - SISEGO que coincidan con los criterios seleccionados."* |
| `MSG-FIJ-9213` | Advertencia | Error temporal al recuperar los 12 campos de `DATA COTIZACIÓN` para un código `CL`. | Mantiene la grilla intacta y muestra notificación de reintento. | *"No fue posible cargar la información técnica de la cotización. Intente nuevamente."* |
| `MSG-FIJ-9214` | Error | Falla técnica al generar la exportación `Excel (.xlsx)` o `CSV (.csv)`. | Mantiene la sesión y filtros activos permitiendo reintentar la descarga. | *"Ocurrió un error al exportar los registros de la bandeja. Intente nuevamente."* |

---

## 7. Desacoplamiento Funcional (Base para Historias de Usuario INVEST)

Para su implementación desacoplada en **Angular 18+** y **Spring Boot 3 (Java 21+)**, el módulo se estructura en **2 capacidades atómicas de solo lectura**:

### 7.1 Catálogo de Capacidades Operativas

#### Capacidad 1: Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO [`HU-FIJ-295`]
* **Propósito Operativo:** Permitir a Gestores TDP y EECC consultar y auditar las solicitudes de cotización PIN provenientes de **Web Smart** aplicando los 4 filtros superiores (`SUB PROYECTO` limitado a `EMPRESAS`/`NEGOCIO`/`MAYORISTA`, `SITUACIÓN` con `PDT COTIZACIÓN`/`PDT APROBACIÓN`, `EECC` y `JEFATURA`) mediante el botón `CONSULTAR`, visualizando la grilla de 13 columnas (incluyendo registros sin `ITEMPLAN` en estado `PDT COTIZACIÓN` y registros enviados por `ROBOT COTIZACION`), buscador en tiempo real, paginación (`15`, `30`, `45`, `Todo`), pantalla completa, impresión y exportación `Excel`/`CSV`.
* **Controles Clave:** Filtros de cabecera, botón `CONSULTAR`, buscador `"Buscar registros..."`, selector de paginación, barra utilitaria de exportación y grilla de 13 columnas con enlace de acción.

#### Capacidad 2: Inspección de Parámetros Técnicos de Trama Web Smart en Modal `DATA COTIZACIÓN` [`HU-FIJ-296`]
* **Propósito Operativo:** Permitir al operador pulsar el botón único de la columna `ACCIÓN` sobre cualquier solicitud (`CODIGO` `CL-XXXXXX`) para abrir la ventana modal de solo lectura **`DATA COTIZACIÓN`** y auditar los 14 atributos técnicos remitidos desde **Web Smart** (`ACCESO CLIENTE`, `TENDIDO EXTERNO`, `DEPARTAMENTO`, `DISTRITO`, `INTERIOR`, `LONGITUD`, `NRO PISOS`, `TIPO CLIENTE`, `PROVINCIA`, `PISO`, `LATITUD`, `NOMBRE ESTUDIO`, `DESCRIPCIÓN` y `DIRECCIÓN`).
* **Controles Clave:** Botón interactivo de fila en columna `ACCIÓN`, diálogo modal `DATA COTIZACIÓN` con campos de solo lectura y botón de cierre sin pérdida de contexto de búsqueda.

### 7.2 Criterios de Aceptación de Referencia (Gherkin BDD)

```gherkin
# language: es
Característica: Consulta y Trazabilidad en Bandeja Cotización PIN - SISEGO (/getCotizacionPinSisego)

  Escenario: Consulta de solicitudes pendientes de cotización provenientes de Web Smart sin ItemPlan
    Dado que un Gestor de Integratel (TDP) con Permiso DB 329 accede a "/getCotizacionPinSisego"
    Cuando selecciona "EMPRESAS" en el filtro "SUB PROYECTO" y "PDT COTIZACIÓN" en el filtro "SITUACIÓN"
    Y acciona el botón "CONSULTAR"
    Entonces el sistema despliega la grilla de 13 columnas paginada en "15 Registros" por defecto
    Y muestra las solicitudes provenientes de Web Smart con su "CODIGO" en formato "CL-XXXXXX" y su código "SISEGO"
    Y presenta vacía la columna "ITEMPLAN" para los registros que aún se encuentran en estado "PDT COTIZACIÓN"
    Y no habilita acciones de cotización directa, aprobación ni rechazo dentro de la bandeja.

  Escenario: Consulta de solicitudes con cotización enviada y trazabilidad de usuario o robot
    Dado que un usuario de Empresa Colaboradora (EECC) con Permiso DB 329 accede a "/getCotizacionPinSisego"
    Cuando selecciona "PDT APROBACIÓN" en el filtro "SITUACIÓN" y acciona "CONSULTAR"
    Entonces el sistema lista únicamente las solicitudes asociadas a su empresa colaboradora
    Y visualiza el "ITEMPLAN" generado, la "FECHA ENVÍO COTIZACIÓN", el "USUARIO COTIZACIÓN" (operador o "ROBOT COTIZACION") y el "ESTADO" correspondiente.

  Escenario: Visualización de parámetros técnicos de Web Smart en modal de solo lectura DATA COTIZACIÓN
    Dado que el usuario visualiza el registro "CL-214265" en la grilla principal
    Cuando hace clic en el botón de la columna "ACCIÓN"
    Entonces el sistema despliega la ventana modal de solo lectura titulada "DATA COTIZACIÓN"
    Y muestra los 14 parámetros técnicos recibidos desde Web Smart: "ACCESO CLIENTE", "TENDIDO EXTERNO", "DEPARTAMENTO", "DISTRITO", "INTERIOR", "LONGITUD", "NRO PISOS", "TIPO CLIENTE", "PROVINCIA", "PISO", "LATITUD", "NOMBRE ESTUDIO", "DESCRIPCIÓN" y "DIRECCIÓN"
    Y al cerrar el modal retorna a la grilla preservando los filtros y la paginación activa.
```

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-16 | Antigravity AI (Analista Docs-as-Code) | Creación del flujo dedicado para `/getCotizacionPinSisego` (Permiso DB `329`, Padre `54` — Planta Interna) con acceso dual TDP/EECC, naturaleza estrictamente de solo lectura, integración de origen Web Smart (`CL` + `SISEGO` sin `ITEMPLAN` en `PDT COTIZACIÓN`), 4 filtros superiores (`EMPRESAS`/`NEGOCIO`/`MAYORISTA`), grilla de 13 columnas y modal técnico `DATA COTIZACIÓN` de 12 campos. |
