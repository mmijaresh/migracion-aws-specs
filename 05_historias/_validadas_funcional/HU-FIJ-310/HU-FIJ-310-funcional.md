---
id: "HU-FIJ-310"
title: "Especificación Funcional: Auditoría Cronológica de Movimientos en Modal LOG COTIZACIÓN (7 Columnas) de CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-044"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
---

# HU-FIJ-310 — Especificación Funcional: Auditoría Cronológica de Movimientos en Modal LOG COTIZACIÓN (7 Columnas) de CONSULTA SISEGO

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `CONSULTA SISEGO` (`/getConsultaCotizacionInd`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETCONSULTACOTIZACIONIND`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-310.md](HU-FIJ-310.md) | [HU-FIJ-310-tecnica.md](HU-FIJ-310-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP — 8 perfiles SSOT de `CONSULTA SISEGO`) o Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Abrir desde la acción de historial/log de la columna `ACCIÓN` en `CONSULTA SISEGO` el modal de solo lectura titulado **`LOG COTIZACIÓN`** con sus **7 columnas exactas** (`CÓDIGO`, `ESTADO`, `USUARIO`, `FECHA`, `USUARIO EDITO`, `FECHA ANTERIOR` y `COMENTARIO`), control de cierre `X` en cabecera y botón inferior **`"Cerrar"`**, visualizando en orden cronológico ascendente todos los hitos desde `SISEGO WEB` hasta el envío, confirmación/rechazo y respuesta final con generación de `ITEMPLAN`,
* **Para:** Auditar de extremo a extremo la secuencia histórica de eventos, calcular tiempos de atención entre hitos (`FECHA` vs. `FECHA ANTERIOR`), identificar a los usuarios intervinientes y consultar comentarios sin abandonar la bandeja.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Las solicitudes de cotización Sisego atraviesan múltiples hitos entre `SISEGO WEB`, la Empresa Colaboradora y el Gestor de Integratel (solicitud inicial, envío de cotización, ediciones/reasignaciones históricas reflejadas en `USUARIO EDITO`, validación/rechazo interno y respuesta final con `ITEMPLAN`). El modal **`LOG COTIZACIÓN`** ofrece la bitácora inmutable ordenada cronológicamente de manera ascendente para auditoría de tiempos de atención y trazabilidad.

* **Dentro del Alcance:**
  * Activación de `mdlLogCotizacion` desde `btnVerLogCotizacion` en cualquier fila de `HU-FIJ-044`.
  * Grilla inmutable `tblLogCotizacion` de 7 columnas exactas en orden cronológico ascendente (`2026-11-19` → `2026-11-23`), tolerando valores vacíos en `ESTADO` (ej. hito final de respuesta `SISEGO WEB`), `USUARIO EDITO`, `FECHA ANTERIOR` y `COMENTARIO`.
  * Control dual de acceso (TDP transversal y EECC aislado por `RN-FIJ-017`) y cierre limpio mediante `X` o `"Cerrar"`.
* **Fuera del Alcance:**
  * La consulta general de los 10 filtros y 25 columnas (`HU-FIJ-044`).
  * El modal `DETALLE COTIZACIÓN` (`HU-FIJ-309`) y la descarga `.zip` / vista `OPTIMAL ROUTE` (`HU-FIJ-311`).

### 2.2 Matriz de Controles y 7 Columnas del Modal (`mdlLogCotizacion`)

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa / Columna | Comportamiento y Ejemplos Corroborados |
| :--- | :--- | :---: | :--- | :--- |
| `btnVerLogCotizacion` | Botón de Fila (`ACCIÓN`) | Sí | Acción de historial/log (`onClick`) | Consulta la bitácora por `CÓDIGO` y abre `mdlLogCotizacion`. |
| `mdlLogCotizacion` | Ventana Modal Solo Lectura | Sí | Título literal **`LOG COTIZACIÓN`** | Solo lectura; al cerrarse preserva filtros y página vigente de `HU-FIJ-044`. |
| `tblLogCotizacion` | Grilla Interna (7 Col.) | Sí | Despliega hitos en orden cronológico ascendente | Exactamente 7 columnas con scroll horizontal controlado. |
| `lblLogCodigo` | Columna 1: **`CÓDIGO`** | Sí | Identificador de la cotización | Ej. `CL-387494`, `CL-484223`. |
| `lblLogEstado` | Columna 2: **`ESTADO`** | No | Hito registrado | Ej. `SISEGO SOLICITA COTIZACIÓN`, `SE ENVIO COTIZACIÓN`; tolera vacío en respuesta final `SISEGO WEB`. |
| `lblLogUsuario` | Columna 3: **`USUARIO`** | Sí | Actor ejecutor del hito | Ej. `SISEGO WEB` o nombre completo (`CHRISTIAN DEIMIS GUTIERREZ`). |
| `lblLogFecha` | Columna 4: **`FECHA`** | Sí | Marca temporal del hito | Formato `YYYY-MM-DD HH:MM:SS` (ej. `2026-11-19 16:53:56`), orden ascendente. |
| `lblLogUsuarioEdito` | Columna 5: **`USUARIO EDITO`** | No | Usuario que editó/reasignó históricamente | Vacío en hitos estándar sin edición directa. |
| `lblLogFechaAnterior` | Columna 6: **`FECHA ANTERIOR`** | No | Marca temporal del hito previo | Permite auditar tiempos transcurridos; tolera valor vacío. |
| `lblLogComentario` | Columna 7: **`COMENTARIO`** | No | Observaciones o sustento de rechazo | Lectura multilínea; tolera valor vacío. |
| `btnCerrarLogX` / `btnCerrarLog` | Botones de Cierre | Sí | Control **`X`** y botón **`"Cerrar"`** (`onClick`) | Cierran el modal sin ejecutar mutaciones. |
| `spnCargaLog` / `tstNotificacionAlerta` | Indicador y Alerta | No | Feedback de carga y aviso de error | Notifica `MSG-FIJ-856` preservando la grilla ante fallo de consulta. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Acceso Dual: 8 Perfiles TDP + 1 Perfil EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para `CONSULTA SISEGO` (Permiso funcional `185`), los **9 perfiles autorizados** auditan el log en estricta solo lectura:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad en Modal `LOG COTIZACIÓN` |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Auditoría transversal de línea de tiempo y SLA entre hitos `SISEGO WEB` / EECC / TDP. |
| `111` | **`IMPLANTACION_SISEGOS_GESTOR`** | Implantación y Sisegos | Gestor TDP | `fija:consulta_sisego:read` | Seguimiento cronológico de eventos hasta la emisión del `ITEMPLAN`. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Verificación territorial de envíos, rechazos y fechas de respuesta. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Soporte operativo e inspección de tramas y comentarios de rechazo. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Supervisión ejecutiva de tiempos de atención (`FECHA` vs. `FECHA ANTERIOR`). |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Consulta histórica de transiciones de expedientes de Planta Externa / HFC. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:consulta_sisego:read` | Soporte transversal de trazabilidad de cotizaciones. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría integral de eventos y verificación de integridad histórica. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_consulta_sisego:read` | Auditoría cronológica **exclusivamente de códigos `CL` asignados a su propia contrata** (`RN-FIJ-017`). |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Inmutabilidad de Bitácora (`RN-GLO-001`, `RN-FIJ-013`):** Ningún actor puede modificar ni eliminar entradas del log cronológico.
* **Aislamiento por Contrata (`RN-FIJ-017`):** Los usuarios EECC reciben `MSG-FIJ-852` si intentan consultar el log de un código `CL` perteneciente a otra empresa colaboradora.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC e Inmutabilidad de Bitácora | Exige sesión vigente (`MSG-FIJ-851`) y scope autorizado; los registros del log son estrictamente de solo lectura. | Seguridad / Auditoría |
| `RN-FIJ-013` | Trazabilidad Completa desde `SISEGO WEB` hasta `ITEMPLAN` | Ordena cronológicamente de forma ascendente desde `SISEGO SOLICITA COTIZACIÓN`, envío EECC, validación TDP y respuesta Web Smart. | Auditoría / Integración |
| `RN-FIJ-017` | Aislamiento ABAC por Empresa Colaboradora | Impide a usuarios EECC consultar el log de códigos `CL` asignados a otra contrata (`MSG-FIJ-852`). | Seguridad / ABAC |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-851` | Seguridad | `"Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones."` | Expiración de sesión al abrir el modal de log. |
| `MSG-FIJ-852` | Seguridad | `"Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."` | Perfil no autorizado o consulta cruzada de EECC. |
| `MSG-FIJ-856` | Error Técnico | `"Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."` | Fallo al recuperar la lista cronológica de movimientos. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Solicitud de Bitácora Cronológica"]
        A(["🟢 Inicio: Usuario pulsa btnVerLogCotizacion en CONSULTA SISEGO"]) --> B{"¿Sesión activa y scope autorizado?"}
        B -- "No" --> C["🔴 Bloqueo: MSG-FIJ-851 / MSG-FIJ-852"]
        B -- "Sí" --> D{"¿Usuario EECC consultando otra contrata?"}
        D -- "Sí" --> E["🔴 Bloqueo ABAC: MSG-FIJ-852"]
        D -- "No" --> F["Consultar historial cronológico ascendente de 7 columnas"]
    end

    subgraph S2 ["2. Despliegue de LOG COTIZACIÓN y Cierre Limpio"]
        F --> G{"¿Consulta exitosa?"}
        G -- "No" --> H["Notificar MSG-FIJ-856 preservando grilla activa"]
        G -- "Sí" --> I["Abrir modal LOG COTIZACIÓN (CÓDIGO, ESTADO, USUARIO, FECHA, USUARIO EDITO, FECHA ANTERIOR, COMENTARIO)"]
        I --> J["Usuario audita hitos desde SISEGO WEB hasta respuesta final y pulsa X o Cerrar"]
        J --> K(["🔴 Fin: Retorno a grilla HU-FIJ-044 sin pérdida de filtros"])
    end

    C --> L(["🔴 Fin: Acceso Denegado"])
    E --> L
    H --> K
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Cargando:** Al pulsar `btnVerLogCotizacion`, activa `spnCargaLog` impidiendo múltiples aperturas concurrentes.
* **Estado con Movimientos:** Despliega `LOG COTIZACIÓN` con cierre `X`, tabla responsiva de 7 columnas en orden cronológico ascendente (`CÓDIGO`, `ESTADO`, `USUARIO`, `FECHA`, `USUARIO EDITO`, `FECHA ANTERIOR`, `COMENTARIO`) y botón inferior `"Cerrar"`.
* **Estado Tolerancia a Vacíos:** Celdas sin valor en `ESTADO`, `USUARIO EDITO`, `FECHA ANTERIOR` o `COMENTARIO` se muestran limpiamente en blanco sin errores visuales.
* **Estado Error:** Muestra notificación `MSG-FIJ-856` o `MSG-FIJ-852` conservando intactos los filtros de `HU-FIJ-044`.

---

## 7. Escenarios Operativos de Referencia

1. **Auditoría Cronológica de Expediente Aprobado:** Un Gestor TDP selecciona `CL-387494` en `CONSULTA SISEGO`, pulsa el control de historial y revisa en `LOG COTIZACIÓN` la secuencia desde `2026-11-19 16:53:56` (`SISEGO WEB` — `SISEGO SOLICITA COTIZACIÓN`) hasta `2026-11-23` (`SE ENVIO COTIZACIÓN` y respuesta final `SISEGO WEB`), cerrando con `"Cerrar"`.
2. **Verificación de Comentarios de Rechazo por EECC:** Un operador EECC revisa los hitos de un código `CL` de su contrata para auditar fechas y observaciones registradas en `COMENTARIO`.
3. **Bloqueo Cruzado EECC:** Un usuario EECC intenta consultar el log de un expediente perteneciente a otra contrata y recibe el rechazo inmediato `MSG-FIJ-852`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-310 @cotizacion @consulta_sisego
Característica: Auditoría Cronológica de Movimientos en Modal LOG COTIZACIÓN (7 Columnas)
  Como Gestor TDP o Empresa Colaboradora (EECC) autorizada en CONSULTA SISEGO
  Quiero consultar la bitácora cronológica de 7 columnas en el modal LOG COTIZACIÓN
  Para auditar todos los hitos, actores, fechas y comentarios desde SISEGO WEB hasta la respuesta final

  @smoke @happy_path
  Escenario: Visualización cronológica exitosa de los 7 campos en el modal LOG COTIZACIÓN
    Dado que un Gestor TDP o usuario EECC visualiza el registro "CL-387494" en "CONSULTA SISEGO"
    Cuando pulsa "btnVerLogCotizacion" en la columna "ACCIÓN"
    Entonces se abre "mdlLogCotizacion" titulado "LOG COTIZACIÓN" con las 7 columnas exactas ("CÓDIGO", "ESTADO", "USUARIO", "FECHA", "USUARIO EDITO", "FECHA ANTERIOR", "COMENTARIO")
    Y muestra los hitos en orden cronológico ascendente desde "SISEGO WEB" ("SISEGO SOLICITA COTIZACIÓN") hasta el envío y respuesta final junto con el cierre "X" y el botón "Cerrar".

  @negative @validation
  Escenario: Notificación controlada cuando falla la recuperación del log cronológico
    Dado que ocurre una incidencia de comunicación al consultar el log de "CL-484223"
    Cuando el usuario pulsa "btnVerLogCotizacion"
    Entonces el sistema notifica "MSG-FIJ-856" sin bloquear ni limpiar la grilla principal.

  @negative @business_rule
  Escenario: Bloqueo de consulta de log perteneciente a otra Empresa Colaboradora
    Dado que un usuario EECC intenta consultar el log de un código "CL" perteneciente a otra contrata
    Cuando el servicio valida "custom:eecc_id"
    Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-852".

  @alternative @cancel
  Escenario: Cierre del modal LOG COTIZACIÓN preservando los filtros de CONSULTA SISEGO
    Dado que el usuario tiene abierto "mdlLogCotizacion"
    Cuando acciona "btnCerrarLog" ("Cerrar") o "btnCerrarLogX" ("X")
    Entonces el modal se cierra sin ejecutar mutaciones y mantiene intactos los filtros y página vigente.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Modal `LOG COTIZACIÓN` (7 Columnas en Orden Cronológico Ascendente)
![Modal LOG COTIZACIÓN de 7 Columnas en CONSULTA SISEGO](assets/Log%20cotizaci%C3%B3n.png)

* **Hallazgos Corroborados:** Título `LOG COTIZACIÓN`, cierre `X` y botón `"Cerrar"`, 7 columnas exactas (`CÓDIGO`, `ESTADO`, `USUARIO`, `FECHA`, `USUARIO EDITO`, `FECHA ANTERIOR`, `COMENTARIO`), secuencia cronológica ascendente (`2026-11-19` → `2026-11-23`) y tolerancia a celdas vacías en hito final `SISEGO WEB`.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación OAuth2 / RBAC) y `HU-FIJ-044` (Grilla principal de 25 columnas de `CONSULTA SISEGO`).
* **Historias Relacionadas:** `HU-FIJ-309` (`DETALLE COTIZACIÓN`), `HU-FIJ-311` (Descarga `.zip` y `OPTIMAL ROUTE`).
* **Flujo Origen:** [sisegos-consultar_cotizacion.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso dual (8 perfiles TDP + 1 perfil EECC con aislamiento `RN-FIJ-017`) documentado con Matriz SoD.
- [x] Las 7 columnas literales (incluyendo `USUARIO EDITO`) y el orden cronológico ascendente fueron contrastados contra `Log cotización.png`.
- [x] Cero referencias a almacenamiento físico, tablas técnicas, colores de UI o rutas absolutas.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional `HU-FIJ-310` basada en `HU-FIJ-310-input.md`, flujo `FL-FIJ-RT-GETCONSULTACOTIZACIONIND` y la evidencia `Log cotización.png`. |
