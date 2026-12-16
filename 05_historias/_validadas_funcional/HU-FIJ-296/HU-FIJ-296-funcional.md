---
id: "HU-FIJ-296"
title: "Especificación Funcional: Visualización de Parámetros Técnicos de Trama Web Smart en Modal DATA COTIZACIÓN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-GETCOTIZACIONPINSISEGO"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-295"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-16"
---

# HU-FIJ-296 — Especificación Funcional: Visualización de Parámetros Técnicos de Trama Web Smart en Modal `DATA COTIZACIÓN`

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Planta Interna (PIN) → `COTIZACIÓN SISEGO / PIN` → Modal `DATA COTIZACIÓN`  
> **Flujo Origen:** [`FL-FIJ-RT-GETCOTIZACIONPINSISEGO`](../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md)  
> **Prerrequisito:** [`HU-FIJ-295`](../HU-FIJ-295/HU-FIJ-295-funcional.md)  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos — Planta Interna)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-16  
> **Documentos Relacionados:** [HU-FIJ-296.md](HU-FIJ-296.md) | [HU-FIJ-296-tecnica.md](HU-FIJ-296-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) o usuario de Empresa Colaboradora (EECC) autorizado en la Bandeja Cotización PIN - SISEGO,
* **Quiero:** Accionar el botón único de la columna `ACCIÓN` (`btnVerDataCotizacion`) sobre cualquier registro listado para desplegar la ventana modal informativa de solo lectura `"DATA COTIZACIÓN"` con los **14 parámetros técnicos** remitidos desde Web Smart (`ACCESO CLIENTE`, `TENDIDO EXTERNO`, `DEPARTAMENTO`, `DISTRITO`, `INTERIOR`, `LONGITUD`, `NRO PISOS`, `TIPO CLIENTE`, `PROVINCIA`, `PISO`, `LATITUD`, `NOMBRE ESTUDIO`, `DESCRIPCIÓN` y `DIRECCIÓN`),
* **Para:** Inspeccionar los requerimientos técnicos de acometida, ubicación geográfica, coordenadas, características del predio y detalle de equipos, gabinetes, puertos, espacio o fibra enviados desde Web Smart, con codificación UTF-8 limpia y sin perder el contexto de búsqueda de la bandeja principal.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

La grilla principal de `COTIZACIÓN SISEGO / PIN` (`HU-FIJ-295`) presenta un resumen operativo de 13 columnas por solicitud. Para auditar los detalles técnicos del cliente y de la sala/acometida remitidos originalmente en la trama de **Web Smart** sin sobrecargar la tabla, cada fila dispone de un único botón en la columna `ACCIÓN` que despliega la ventana modal **`DATA COTIZACIÓN`**.

* **Dentro del Alcance:**
  * Disparo del modal desde `btnVerDataCotizacion` en la columna `ACCIÓN` para cualquier solicitud, ya sea en `PDT COTIZACIÓN` (sin `ITEMPLAN`) o en estados posteriores (`PDT APROBACION`, `APROBADO`, `RECHAZADO`).
  * Presentación en modo **estrictamente de solo lectura** de los **14 parámetros técnicos** dispuestos en 2 columnas de 6 campos más 2 bloques inferiores de ancho completo (`DESCRIPCIÓN` y `DIRECCIÓN`).
  * Representación consistente con guion `-` cuando un parámetro opcional llega vacío en la trama.
  * **Mejoras TO-BE corroboradas:** (1) Garantía de codificación UTF-8 limpia para eliminar corrupción de caracteres acentuados (mojibake legacy en `DIRECCIÓN`), y (2) incorporación de un botón explícito de cierre (`btnCerrarModal`) adicional al clic en backdrop y tecla `ESC`.
* **Fuera del Alcance:**
  * Edición, corrección o reenvío de parámetros hacia Web Smart.
  * Registro de cotizaciones, aprobaciones o rechazos desde el modal.
  * Filtrado, paginación y exportación de la grilla principal (cubiertos en `HU-FIJ-295`).

### 2.2 Matriz de Controles y los 14 Parámetros del Modal (`mdlDataCotizacion`)

| N° | Identificador Control | Etiqueta en Modal | Ubicación | Ejemplo Real / Comportamiento |
| :---: | :--- | :--- | :---: | :--- |
| **-** | `btnVerDataCotizacion` | Columna `ACCIÓN` | Grilla | Botón único por fila (ícono de documento/tablero); dispara apertura del modal (`onClick`). |
| **-** | `mdlDataCotizacion` | **`DATA COTIZACIÓN`** | Diálogo | Contenedor modal de solo lectura con `spnCargaModal` durante carga. |
| **1** | `lblAccesoCliente` | `ACCESO CLIENTE` | Col. Izquierda | Ej. `Canalizado`, `Aereo`, `Subterraneo`. Si llega vacío muestra `-`. |
| **2** | `lblTendidoExterno` | `TENDIDO EXTERNO` | Col. Izquierda | Ej. `Mixto`, `SI`, `NO`. Si llega vacío muestra `-`. |
| **3** | `lblDepartamento` | `DEPARTAMENTO` | Col. Izquierda | Ej. `Arequipa`, `Lima`. Solo lectura. |
| **4** | `lblDistritoModal` | `DISTRITO` | Col. Izquierda | Ej. `Arequipa`, `Lince`. Solo lectura. |
| **5** | `lblInterior` | `INTERIOR` | Col. Izquierda | Ej. `213` o `-` si no aplica. Solo lectura. |
| **6** | `lblLongitud` | `LONGITUD` | Col. Izquierda | Coordenada decimal (ej. `-71.5372265`). Solo lectura. |
| **7** | `lblNroPisos` | `NRO PISOS` | Col. Derecha | Cantidad total de pisos del predio (ej. `8` o `-` si llega vacío). |
| **8** | `lblTipoCliente` | `TIPO CLIENTE` | Col. Derecha | Ej. `Edificio Monocliente`. Solo lectura. |
| **9** | `lblProvincia` | `PROVINCIA` | Col. Derecha | Ej. `Arequipa`, `Lima`. Solo lectura. |
| **10** | `lblPiso` | `PISO` | Col. Derecha | Piso específico del punto de instalación (`-` si llega vacío). |
| **11** | `lblLatitud` | `LATITUD` | Col. Derecha | Coordenada decimal (ej. `-16.4010052`). Solo lectura. |
| **12** | `lblNombreEstudio` | `NOMBRE ESTUDIO` | Col. Derecha | Ej. `ESTUDIO PLANTA INTERNA`. Solo lectura. |
| **13** | `txtDescripcionTecnica` | `DESCRIPCIÓN` | Ancho Completo | Comentario/detalle técnico multilínea de Web Smart (equipos, gabinetes, puertos, espacio, fibra, ej. `alta de L2L remoto - AREQUIPA... CABLEADOS DESDE ODF HASTA EQUIPO METRO`). |
| **14** | `lblDireccion` | `DIRECCIÓN` | Ancho Completo | Dirección postal completa con decodificación UTF-8 estricta (ej. `Calle Álvarez Thomas 213, Arequipa, Peru`). |
| **-** | `btnCerrarModal` | `Cerrar` / `X` | Modal (TO-BE) | Cierra el modal sin alterar la grilla ni los filtros activos (complementa `ESC` y backdrop). |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Acceso Dual: Gestor TDP y EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija y la validación funcional de acceso dual para la inspección del modal `DATA COTIZACIÓN`, el acceso de **solo lectura** corresponde a los siguientes perfiles:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad y Atribuciones en el Modal |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:pin_sisego:read` | Inspección de los 14 parámetros técnicos de Web Smart para solicitudes a nivel nacional/zonal. |
| `119` | **`DESPLIEGUE_REDES_JEFE`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:pin_sisego:read` | Auditoría ejecutiva de condiciones técnicas de acometida, coordenadas y requerimientos de red. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:pin_sisego:read` | Verificación técnica del predio (`ACCESO CLIENTE`, `TENDIDO EXTERNO`, `DESCRIPCIÓN`) previa a seguimiento operativo. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:pin_sisego:read` | Soporte técnico y contraste de la trama recibida desde Web Smart frente al expediente en PlanObra. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:pin_sisego:read` | Revisión gerencial de solicitudes especiales (`NOMBRE ESTUDIO`, `TIPO CLIENTE`, `DESCRIPCIÓN`). |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:pin_sisego:read` | Trazabilidad de datos técnicos recibidos para resolución de incidencias de flujo. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Gestor TDP | `fija:pin_sisego:read` | Auditoría técnica de integridad de tramas y validación de codificación UTF-8. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras (EECC) | EECC | `fija:eecc_pin_sisego:read` | Inspección en modo **solo lectura** de los 14 atributos técnicos exclusivamente para solicitudes asignadas a su propia contrata. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Inmutabilidad de Trama de Origen (`RN-GLO-001`, `RN-GLO-002`):** Ningún perfil autorizado puede modificar, editar ni reenviar los 14 parámetros técnicos de Web Smart desde `DATA COTIZACIÓN`; la ventana es estrictamente informativa.
* **Control Anti-IDOR y Aislamiento por Contrata (`RN-FIJ-017`):** Los usuarios con perfil `TERRITORIO_INGENIERIA_CONTRATAS` (`127`) solo pueden consultar el modal `DATA COTIZACIÓN` de códigos `CL-XXXXXX` pertenecientes a su Empresa Colaboradora. Cualquier intento de consulta sobre registros de otra contrata es bloqueado con `MSG-FIJ-9211`.
* **Bloqueo Perimetral a Perfiles No Autorizados:** Cualquier sesión sin scope `fija:pin_sisego:read` o `fija:eecc_pin_sisego:read` es rechazada con `MSG-FIJ-9211` (y `MSG-FIJ-9210` ante sesión expirada).

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Inmutabilidad de Datos de Origen | Los 14 campos de `mdlDataCotizacion` son estrictamente de solo lectura y no admiten edición. | Integridad / Bloqueante |
| `RN-GLO-002` | Autenticación y Control de Acceso Dual | Exige sesión vigente y scope autorizado para Gestor TDP o EECC. | Seguridad / Bloqueante |
| `RN-FIJ-001` | Disponibilidad Independiente de ItemPlan | El detalle técnico se consulta por `CODIGO` (`CL-XXXXXX`), funcionando con o sin `ITEMPLAN` generado. | Negocio |
| `RN-FIJ-013` | Fidelidad de Trama Web Smart y UTF-8 | Muestra los 14 atributos exactos de Web Smart, sustituye valores vacíos por `-` y asegura decodificación UTF-8 sin corrupción de tildes ni ñ. | Integración |
| `RN-FIJ-017` | Validación de Titularidad EECC | Impide que un usuario EECC consulte el detalle técnico de una solicitud perteneciente a otra Empresa Colaboradora. | Seguridad |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-9210` | Seguridad | `"Su sesión ha caducado. Ingrese nuevamente para consultar la bandeja."` | Sesión expirada al abrir el modal. |
| `MSG-FIJ-9211` | Seguridad | `"Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO."` | Sin permiso o intento de consultar registro de otra EECC. |
| `MSG-FIJ-9213` | Advertencia | `"No fue posible cargar la información técnica de la cotización. Intente nuevamente."` | Error técnico temporal al consultar el detalle. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo desde Bandeja Principal (HU-FIJ-295)"]
        A(["🟢 Usuario visualiza registro CL-XXXXXX en grilla"]) --> B["Clic en botón de columna ACCIÓN (btnVerDataCotizacion)"]
        B --> C["Abrir diálogo modal DATA COTIZACIÓN (mdlDataCotizacion) con spnCargaModal"]
    end

    subgraph S2 ["2. Validación de Seguridad y Carga de 14 Campos"]
        C --> D{"¿Sesión activa, scope válido y titularidad EECC conforme?"}
        D -- "No (401)" --> E["🔴 Mostrar MSG-FIJ-9210 y redirigir a login"]
        D -- "No (403)" --> F["🔴 Mostrar MSG-FIJ-9211 y cerrar modal"]
        D -- "Sí" --> G{"¿Consulta de trama Web Smart exitosa?"}
        G -- "No" --> H["Mostrar alerta MSG-FIJ-9213 conservando la grilla"]
        G -- "Sí" --> I["Renderizar 14 parámetros de solo lectura en UTF-8 (nulos como '-')"]
    end

    subgraph S3 ["3. Inspección y Cierre sin Mutación"]
        I --> J["Usuario inspecciona 6 cols izq + 6 cols der + DESCRIPCIÓN + DIRECCIÓN"]
        J --> K["Cerrar modal vía btnCerrarModal, backdrop o tecla ESC"]
        K --> L(["🔴 Fin: Retorno a grilla preservando filtros y paginación"])
    end
```

---

## 6. Prototipo Conceptual y Estados del Modal (To-Be)

* **Estado Cargando:** Diálogo centrado con cabecera `DATA COTIZACIÓN` y `spnCargaModal` visible mientras se recupera el detalle.
* **Estado Cargado (Solo Lectura):** Grilla limpia de 2 columnas con 6 atributos cada una seguida de 2 bloques inferiores de ancho completo (`DESCRIPCIÓN` y `DIRECCIÓN`), sin cajas editables ni botones de guardado. Los valores nulos se exhiben como `-`.
* **Estado Error Temporal:** Cierra el spinner y presenta notificación `MSG-FIJ-9213` sin recargar ni limpiar la grilla principal.

---

## 7. Escenarios Operativos de Referencia

1. **Revisión de Solicitud Reciente sin ItemPlan (`PDT COTIZACIÓN`):** Un gestor TDP abre `DATA COTIZACIÓN` para `CL-214265`, revisa `ACCESO CLIENTE`, `TENDIDO EXTERNO`, coordenadas (`LATITUD`/`LONGITUD`) y el detalle técnico en `DESCRIPCIÓN` para validar viabilidad en central.
2. **Inspección de Registro en Arequipa (`CL-341582`):** Un usuario EECC consulta el modal de su registro asignado, observa `ACCESO CLIENTE: Canalizado`, `TENDIDO EXTERNO: Mixto`, `INTERIOR: 213`, `NRO PISOS: -`, `PISO: -`, `DESCRIPCIÓN` completa de cableado ODF a equipo Metro y `DIRECCIÓN: Calle Álvarez Thomas 213, Arequipa, Peru` correctamente acentuada en UTF-8.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-296 @planta_interna @data_cotizacion
Característica: Visualización de Parámetros Técnicos de Trama Web Smart en Modal DATA COTIZACIÓN
  Como Gestor de Integratel (TDP) o usuario de Empresa Colaboradora (EECC) autorizado
  Quiero abrir el modal de solo lectura DATA COTIZACIÓN desde la columna ACCIÓN
  Para revisar los 14 parámetros técnicos enviados desde Web Smart sin alterar la bandeja

  @smoke @happy_path
  Escenario: Despliegue exitoso de los 14 parámetros técnicos en UTF-8 con manejo de vacíos
    Dado que el usuario autorizado visualiza el registro "CL-341582" en la Bandeja Cotización PIN - SISEGO
    Cuando hace clic en "btnVerDataCotizacion" en la columna "ACCIÓN"
    Entonces el sistema abre "mdlDataCotizacion" con título "DATA COTIZACIÓN"
    Y muestra los 6 campos de la columna izquierda: "ACCESO CLIENTE", "TENDIDO EXTERNO", "DEPARTAMENTO", "DISTRITO", "INTERIOR" y "LONGITUD"
    Y muestra los 6 campos de la columna derecha: "NRO PISOS", "TIPO CLIENTE", "PROVINCIA", "PISO", "LATITUD" y "NOMBRE ESTUDIO"
    Y muestra los 2 bloques inferiores de ancho completo: "DESCRIPCIÓN" y "DIRECCIÓN" con codificación UTF-8 limpia
    Y muestra "-" en los campos opcionales vacíos (ej. "NRO PISOS" y "PISO")
    Y todos los campos son de estricta solo lectura.

  @happy_path @without_itemplan
  Escenario: Apertura del modal para una solicitud en estado PDT COTIZACIÓN sin ItemPlan
    Dado que existe un registro "CL-214265" en estado "PDT COTIZACIÓN" con columna "ITEMPLAN" vacía
    Cuando el usuario pulsa "btnVerDataCotizacion"
    Entonces el modal "DATA COTIZACIÓN" carga normalmente los 14 parámetros técnicos de Web Smart asociados al código "CL-214265".

  @negative @validation
  Escenario: Manejo de falla temporal al consultar el detalle técnico
    Dado que el servicio backend presenta un error temporal al consultar el detalle técnico
    Cuando el usuario intenta abrir "mdlDataCotizacion"
    Entonces el sistema muestra la notificación "MSG-FIJ-9213"
    Y mantiene intacta la grilla principal y los filtros aplicados.

  @negative @business_rule
  Escenario: Bloqueo de consulta cruzada (anti-IDOR) para usuarios EECC
    Dado que un usuario EECC de "COBRA" intenta consultar el detalle técnico de un código "CL-169491" asignado a otra contrata
    Cuando el sistema valida la titularidad de la empresa colaboradora
    Entonces bloquea la respuesta y despliega "MSG-FIJ-9211".

  @alternative @cancel
  Escenario: Cierre del modal preservando estado de la bandeja
    Dado que "mdlDataCotizacion" se encuentra abierto
    Cuando el usuario pulsa "btnCerrarModal", hace clic fuera del diálogo o presiona la tecla ESC
    Entonces el modal se cierra sin ejecutar cambios y retorna a la grilla manteniendo los filtros y la página activa.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

![Modal DATA COTIZACIÓN - COTIZACIÓN SISEGO / PIN](assets/Data%20Cotización.png)

* **Hallazgos Corroborados en la Captura:**
  * Título del modal: `DATA COTIZACIÓN`.
  * Disposición real de **14 campos**: 6 a la izquierda (`ACCESO CLIENTE: Canalizado`, `TENDIDO EXTERNO: Mixto`, `DEPARTAMENTO: Arequipa`, `DISTRITO: Arequipa`, `INTERIOR: 213`, `LONGITUD: -71.5372265`), 6 a la derecha (`NRO PISOS: -`, `TIPO CLIENTE: Edificio Monocliente`, `PROVINCIA: Arequipa`, `PISO: -`, `LATITUD: -16.4010052`, `NOMBRE ESTUDIO: ESTUDIO PLANTA INTERNA`) y 2 bloques inferiores (`DESCRIPCIÓN` y `DIRECCIÓN`).
  * Mejoras TO-BE identificadas: corrección de encoding UTF-8 en `DIRECCIÓN` (`Calle Ã lvarez Thomas 213` → `Calle Álvarez Thomas 213`) e incorporación de botón explícito de cierre `btnCerrarModal`.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisito:** [`HU-FIJ-295`](../HU-FIJ-295/HU-FIJ-295-funcional.md) (Bandeja Cotización PIN - SISEGO — Consulta, Filtrado y Grilla).
* **Flujo Origen:** [cotizacion_pin_sisego.md](../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md) y [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Los 14 parámetros exactos de `Data Cotización.png` están documentados y validados.
- [x] Cero entidades de base de datos, SQL o código legacy en la narrativa funcional.
- [x] Mejoras TO-BE (UTF-8 estricto y `btnCerrarModal`) formalizadas.
- [x] Evidencia local enlazada de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-16 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional `HU-FIJ-296` basada en `HU-FIJ-296-input.md`, flujo `FL-FIJ-RT-GETCOTIZACIONPINSISEGO` y evidencia `Data Cotización.png`. |
| `1.0.1` | 2026-12-16 | Antigravity AI (Analista Docs-as-Code) | Incorporación quirúrgica de la Sección `3. Actores y Matriz de Responsabilidades (SoD)` con el desglose de perfiles RBAC autorizados (TDP + EECC) y controles SoD / anti-IDOR. |
