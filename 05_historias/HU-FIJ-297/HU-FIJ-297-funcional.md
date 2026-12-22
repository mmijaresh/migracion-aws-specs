---
id: "HU-FIJ-297"
title: "Especificación Funcional: Auditoría Técnica en Modal DETALLE COTIZACIÓN y Descarga de Evidencias ZIP en Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-037"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-015"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-297 — Especificación Funcional: Auditoría Técnica en Modal DETALLE COTIZACIÓN y Descarga de Evidencias ZIP en Confirmar Cotización

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `CONFIRMAR COTIZACIÓN` (`/getBandejaValidCotizacion`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-297.md](HU-FIJ-297.md) | [HU-FIJ-297-tecnica.md](HU-FIJ-297-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP — operador exclusivo de validación de cotizaciones Sisegos),
* **Quiero:** Inspeccionar desde la columna `ACCIÓN` de `CONFIRMAR COTIZACIÓN` el modal de solo lectura `"DETALLE COTIZACIÓN"` estructurado en sus 3 secciones exactas (`CENTRAL OTRO OPERADOR`, `DATOS SISEGO` y `DATOS FORMULARIO COTIZACIÓN`, totalizando 29 campos) con botón `"Cerrar"`, así como descargar en un único archivo comprimido `.zip` todos los documentos adjuntos cargados por la Empresa Colaboradora (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`),
* **Para:** Auditar íntegramente los parámetros técnicos, metrados de planta externa, declaraciones de permisos y sustentos documentales remitidos por la EECC antes de confirmar la cotización hacia **Web Smart** (`sisego web`) o devolverla con observaciones hacia `PDT COTIZACIÓN`.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Antes de autorizar el envío de una cotización individual hacia la plataforma externa **Web Smart** (`sisego web`), el Gestor de Integratel (TDP) que visualiza la cola `PDT CONFIRMACIÓN` en la bandeja `CONFIRMAR COTIZACIÓN` (`HU-FIJ-037`) necesita contrastar en detalle la propuesta técnica enviada por la Empresa Colaboradora (EECC): si interviene un nodo de otro operador, las características comerciales y técnicas del Sisego (operador, tipo de diseño, enlace, acceso, tendido externo, duración, estudio, tipo de cliente, clasificación, EBC) y los 17 atributos del formulario de cotización (nodos principal y respaldo, facilidades de red, CTO, estación, metrados aéreos/subterráneos/canalización, cámaras, postes, permisos SEIA/MML-MTC/INC y comentarios), además de revisar los 3 sustentos documentales (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`).

* **Comportamiento Funcional Corroborado en Pantalla Real:**
  * **Modal de solo lectura de 3 secciones / 29 campos exactos:** Al accionar `btnVerDetalle` en la columna `ACCIÓN`, se despliega la ventana modal `"DETALLE COTIZACIÓN"` organizada verticalmente en 3 paneles seccionales (`CENTRAL OTRO OPERADOR` con 2 campos, `DATOS SISEGO` con 10 campos y `DATOS FORMULARIO COTIZACIÓN` con 17 campos) con desplazamiento vertical interno y sin ningún control editable.
  * **Tolerancia limpia a atributos opcionales vacíos:** Campos como `NODO OTRO OPERADOR`, `OPERADOR`, `NOMBRE EBC` o `COMENTARIO` pueden carecer de valor según el caso operativo; el modal los presenta vacíos (o con separador informativo neutro) sin producir errores de renderizado.
  * **Normalización ortográfica To-Be:** En la pantalla As-Is figuran los literales `NOMBRE ESTACIÓN / CÓDIGO UNICO`, `METRO TENDIDO SUBTERRANEO` y `COMENTARIO.:` (con punto adicional); en la versión To-Be se homologan respectivamente a `NOMBRE ESTACIÓN / CÓDIGO ÚNICO`, `METRO TENDIDO SUBTERRÁNEO` y `COMENTARIO`.
  * **Preservación intacta de la bandeja padre:** Al accionar `"Cerrar"` (`btnCerrarDetalle`) o presionar la tecla `Escape`, el modal se cierra sin ejecutar cambios en servidor y conserva exactamente los filtros activos, el texto del buscador rápido y la página vigente de `HU-FIJ-037`.
  * **Empaquetado íntegro `.zip` de 3 evidencias:** Al accionar `btnDescargarZip` en la columna `ACCIÓN`, el sistema empaqueta en un solo archivo `.zip` identificado con el código `CL` los documentos `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`; ante ausencia de archivos en el repositorio documental informa de manera controlada con `MSG-FIJ-855`.
* **Dentro del Alcance:**
  * Control de acceso exclusivo Integratel TDP (`SOD-FIJ-001`) para la consulta del modal de detalle y la descarga del paquete `.zip`.
  * Apertura, renderizado solo lectura de los 29 atributos agrupados en sus 3 secciones y cierre limpio del modal `"DETALLE COTIZACIÓN"`.
  * Solicitud, empaquetado en `.zip` y descarga directa de los 3 sustentos (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`), con retroalimentación de progreso (`spnDescargaZip`) y manejo controlado de adjuntos ausentes (`MSG-FIJ-855`).
* **Fuera del Alcance:**
  * La carga inicial automática, filtros superiores, paginación y exportación Excel/CSV de la grilla principal (cubierta en `HU-FIJ-037`).
  * La ejecución de los modales transaccionales de Confirmación hacia Web Smart o Rechazo con observación obligatoria como rollback a `PDT COTIZACIÓN` (cubierta en `HU-FIJ-298`).
  * La edición, sustitución o carga de campos técnicos o archivos adjuntos desde la bandeja de validación.

### 2.2 Matriz de Controles Operativos y Contenedores UI

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `btnVerDetalle` | Control de Fila (Col. `ACCIÓN`) | Sí | Dispara la consulta del detalle técnico del expediente por `CÓDIGO` (`onClick`). | Habilitado exclusivamente para perfiles TDP autorizados; invoca la consulta de solo lectura y abre `mdlDetalleCotizacion`. |
| `btnDescargarZip` | Control de Fila (Col. `ACCIÓN`) | Sí | Dispara la descarga empaquetada `.zip` de los 3 adjuntos (`onClick`). | Activa `spnDescargaZip` previniendo clics duplicados; descarga el paquete con `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)` o muestra `MSG-FIJ-855`. |
| `mdlDetalleCotizacion` | Ventana Modal Solo Lectura | Sí | Título literal **`DETALLE COTIZACIÓN`**. Agrupa 3 paneles seccionales con scroll vertical interno. | Bloquea el fondo mientras recupera los 29 campos; no permite edición; conserva intacta la grilla de `HU-FIJ-037` al cerrarse. |
| `pnlCentralOtroOperador` | Panel Seccional (Sección 1) | Sí | Encabezado **`CENTRAL OTRO OPERADOR`**. | Dispone 2 campos de solo lectura en 2 columnas (`lblNodoOtroOperadorFlag`, `lblNodoOtroOperador`). |
| `pnlDatosSisego` | Panel Seccional (Sección 2) | Sí | Encabezado **`DATOS SISEGO`**. | Dispone 10 campos de solo lectura en disposición de 3 columnas (`lblOperador` hasta `lblNombreEbc`). |
| `pnlDatosFormularioCotizacion` | Panel Seccional (Sección 3) | Sí | Encabezado **`DATOS FORMULARIO COTIZACIÓN`**. | Dispone 17 campos de solo lectura en disposición de 2 columnas (`lblNodoPrincipal` hasta `lblComentario`). |
| `btnCerrarDetalle` | Botón de Cierre | Sí | Rotulado **`"Cerrar"`** (`onClick` / tecla `Escape`). | Cierra `mdlDetalleCotizacion` y retorna el foco a la grilla sin alterar filtros, ordenamiento ni paginación. |
| `spnDescargaZip` | Indicador de Progreso | No | Retroalimentación visual durante la lectura del detalle o generación del `.zip`. | Deshabilita temporalmente el control accionado para prevenir solicitudes concurrentes duplicadas. |
| `tstNotificacionAlerta` | Notificación de Sistema | No | Informa sesión caducada, bloqueo de seguridad o falta de adjuntos disponibles. | Presenta los textos oficiales `MSG-FIJ-791`, `MSG-FIJ-792` y `MSG-FIJ-855`. |

### 2.3 Matriz Completa de los 29 Campos del Modal `"DETALLE COTIZACIÓN"` (Solo Lectura)

#### Sección 1: `CENTRAL OTRO OPERADOR` (2 Campos — 2 Columnas)

| N° | Etiqueta Oficial en Modal | Identificador Control | Tipo / Formato | Ejemplo Real Corroborado y Comportamiento |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`NODO OTRO OPERADOR?`** | `lblNodoOtroOperadorFlag` | Indicador (`SI` / `NO`) | Ej. `NO`. Indica si la solución involucra infraestructura de un nodo de otro operador. |
| **2** | **`NODO OTRO OPERADOR`** | `lblNodoOtroOperador` | Texto (opcional) | Vacío cuando `NODO OTRO OPERADOR? = NO`; muestra la denominación del nodo externo cuando aplica. |

#### Sección 2: `DATOS SISEGO` (10 Campos — 3 Columnas)

| N° | Etiqueta Oficial en Modal | Identificador Control | Tipo / Formato | Ejemplo Real Corroborado y Comportamiento |
| :---: | :--- | :--- | :--- | :--- |
| **3** | **`OPERADOR`** | `lblOperador` | Texto (opcional) | Vacío cuando no interviene operador alterno; en caso contrario exhibe su razón social. |
| **4** | **`TIPO DISEÑO`** | `lblTipoDiseno` | Texto | Ej. `CREACIÓN NAP`. Tipología de ingeniería definida para el estudio Sisego. |
| **5** | **`TIPO ENLACE`** | `lblTipoEnlace` | Texto | Ej. `TDP - CLIENTE`. Esquema de interconexión del enlace corporativo. |
| **6** | **`ACCESO CLIENTE`** | `lblAccesoCliente` | Texto | Ej. `AEREO`. Modalidad de acometida hacia el local del cliente. |
| **7** | **`TENDIDO EXTERNO`** | `lblTendidoExterno` | Texto | Ej. `MIXTO`. Naturaleza del despliegue en planta externa. |
| **8** | **`DURACIÓN`** | `lblDuracion` | Numérico (días) | Ej. `75`. Plazo estimado en días calendario para ejecución del enlace. |
| **9** | **`NOMBRE ESTUDIO`** | `lblNombreEstudio` | Texto | Ej. `ESTUDIO FO PRINCIPAL`. Denominación del estudio técnico asociado. |
| **10** | **`TIPO CLIENTE`** | `lblTipoCliente` | Texto | Ej. `EDIFICIO MONOCLIENTE`. Clasificación del predio o cliente corporativo. |
| **11** | **`CLASIFICACIÓN`** | `lblClasificacion` | Texto | Ej. `ESTUDIO ESPECIAL GRIS`. Categorización operativa asignada al estudio Sisego. |
| **12** | **`NOMBRE EBC`** | `lblNombreEbc` | Texto (opcional) | Ej. `VALLECITO_AREQUIPA`. Estación Base Celular asociada cuando el enlace utiliza infraestructura EBC. |

#### Sección 3: `DATOS FORMULARIO COTIZACIÓN` (17 Campos — 2 Columnas)

| N° | Etiqueta Oficial en Modal | Identificador Control | Tipo / Formato | Ejemplo Real Corroborado y Comportamiento |
| :---: | :--- | :--- | :--- | :--- |
| **13** | **`NODO PRINCIPAL`** | `lblNodoPrincipal` | Texto | Ej. `ARAR-AREQUIPA PRX`. Central o nodo principal desde el cual se alimenta el enlace. |
| **14** | **`NODO RESPALDO`** | `lblNodoRespaldo` | Texto | Ej. `ARAR-AREQUIPA PRX`. Central o nodo de respaldo asignado a la cotización. |
| **15** | **`FACILIDADES DE RED`** | `lblFacilidadesRed` | Alfanumérico / Texto | Ej. `AR00259`. Identificación de facilidades de red disponibles declaradas por la EECC. |
| **16** | **`CANT. CTO`** | `lblCantCto` | Numérico entero | Ej. `1`. Cantidad de cajas terminales ópticas (CTO) proyectadas. |
| **17** | **`NOMBRE ESTACIÓN / CÓDIGO UNICO`** *(To-Be: `NOMBRE ESTACIÓN / CÓDIGO ÚNICO`)* | `lblNombreEstacionCodigoUnico` | Texto | Ej. `VALLECITO - AR00259`. Nombre y código único de estación vinculada. |
| **18** | **`TIPO ESTACIÓN`** | `lblTipoEstacion` | Texto | Ej. `EBC`. Clasificación del tipo de estación asociada. |
| **19** | **`METRO TENDIDO AÉREO`** | `lblMetroTendidoAereo` | Numérico (metros) | Ej. `700`. Longitud en metros de cableado aéreo cotizado. |
| **20** | **`METRO TENDIDO SUBTERRANEO`** *(To-Be: `METRO TENDIDO SUBTERRÁNEO`)* | `lblMetroTendidoSubterraneo` | Numérico (metros) | Ej. `500`. Longitud en metros de tendido subterráneo cotizado. |
| **21** | **`METRO CANALIZACIÓN`** | `lblMetroCanalizacion` | Numérico (metros) | Ej. `0`. Longitud en metros de nueva canalización declarada. |
| **22** | **`CANT. CÁMARAS NUEVAS`** | `lblCantCamarasNuevas` | Numérico entero | Ej. `0`. Cantidad de cámaras nuevas contempladas en obra civil. |
| **23** | **`CANT. POSTES NUEVOS`** | `lblCantPostesNuevos` | Numérico entero | Ej. `3`. Cantidad de postes nuevos proyectados. |
| **24** | **`CANT. POSTES APOYO`** | `lblCantPostesApoyo` | Numérico entero | Ej. `0`. Cantidad de postes de apoyo contemplados. |
| **25** | **`CANT. APERTURA CÁMARA`** | `lblCantAperturaCamara` | Numérico entero | Ej. `5`. Cantidad de aperturas de cámara requeridas en ruta. |
| **26** | **`REQUIERE SEIA`** | `lblRequiereSeia` | Indicador (`SI` / `NO`) | Ej. `SI`. Declara si la obra requiere evaluación ambiental SEIA. |
| **27** | **`REQUIERE APROB. MML MTC`** | `lblRequiereAprobMmlMtc` | Indicador (`SI` / `NO`) | Ej. `SI`. Declara si requiere aprobación municipal MML o ministerial MTC. |
| **28** | **`REQUIERE APROB. INC.`** | `lblRequiereAprobInc` | Indicador (`SI` / `NO`) | Ej. `NO`. Declara si requiere aprobación del Ministerio de Cultura / INC (PMA). |
| **29** | **`COMENTARIO`** *(As-Is: `COMENTARIO.:`)* | `lblComentario` | Texto multilínea (opcional) | Vacío en la captura corroborada; muestra observaciones técnicas libres registradas por la EECC cuando existen. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Integratel TDP — 7 Perfiles SSOT)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `CONFIRMAR COTIZACIÓN` (Permiso oficial `187` — *Bandeja Validación Cotización Sisegos*, agrupado bajo *Cotización*), los únicos 7 perfiles autorizados pertenecen a Integratel (TDP):

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad y Atribuciones en la Auditoría y Descarga |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | **Gestor TDP (Principal)** | `fija:cotizacion_sisego:validate` | **Operador Principal:** Inspecciona los 29 campos de `DETALLE COTIZACIÓN` y descarga el paquete `.zip` (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`) antes de confirmar o rechazar. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Audita metrados, permisos y sustentos documentales de cotizaciones zonales en `PDT CONFIRMACIÓN`. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Brinda soporte técnico en la revisión de parámetros del Sisego y verificación de adjuntos `.zip`. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Realiza auditoría ejecutiva de propuestas técnicas y documentos de cotizaciones críticas o de alto importe. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Verifica parámetros de Planta Externa / HFC, tendidos, postes, cámaras y rutas KMZ antes de la aprobación. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:cotizacion_sisego:validate` | Soporte transversal del proceso de validación y verificación de integridad documental. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría técnica de consistencia de datos y verificación de disponibilidad documental en incidencias. |

### 3.2 Matriz de Segregación de Funciones (SoD — `SOD-FIJ-001`)

* **Exclusividad Absoluta de Integratel TDP (`RN-GLO-002` / `SOD-FIJ-001`):** Ningún perfil de Empresa Colaboradora (EECC), incluyendo `TERRITORIO_INGENIERIA_CONTRATAS`, puede consultar el modal `"DETALLE COTIZACIÓN"` ni descargar el paquete `.zip` desde los servicios de `CONFIRMAR COTIZACIÓN`.
* **Inmutabilidad durante la Auditoría (`RN-GLO-001`):** El Gestor TDP inspecciona la propuesta en modo estrictamente de solo lectura; si detecta errores en metrados, permisos o documentos del `.zip`, no los corrige manualmente sino que ejecuta el rechazo motivado en `HU-FIJ-298` para que la EECC realice la recotización en `HU-FIJ-034`.
* **Control Perimetral de Acceso:** Cualquier petición emitida por un usuario EECC o sin los scopes autorizados (`fija:cotizacion_sisego:validate` / `fija:admin:soporte`) recibe el bloqueo inmediato `MSG-FIJ-792`.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC e Inmutabilidad de `DETALLE COTIZACIÓN` | El modal `mdlDetalleCotizacion` exige autenticación TDP (`fija:cotizacion_sisego:validate` o `fija:admin:soporte`) y renderiza sus 29 campos estrictamente en modo solo lectura; cualquier atributo opcional vacío se exhibe sin errores de interfaz. | Seguridad / Integridad |
| `RN-GLO-002` | Exclusión SoD de Contratistas (`SOD-FIJ-001`) | Ningún perfil de Empresa Colaboradora (EECC) puede invocar la lectura del detalle técnico ni la descarga documental `.zip` dentro de la bandeja de validación. | Seguridad / SoD |
| `RN-FIJ-015` | Empaquetado Documental Íntegro en `.zip` | La descarga documental desde `btnDescargarZip` debe incluir de forma íntegra los 3 adjuntos cargados por la EECC (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`) en un único paquete `.zip`, notificando de forma controlada con `MSG-FIJ-855` si no existen archivos disponibles en el repositorio documental. | Integridad / Negocio |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-791` | Seguridad | `"Su sesión ha caducado. Ingrese nuevamente para continuar."` | Expiración de sesión al solicitar el detalle técnico o la descarga `.zip`. |
| `MSG-FIJ-792` | Seguridad | `"Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos."` | Intento de invocación por usuario EECC (`SOD-FIJ-001`) o usuario sin permiso autorizado. |
| `MSG-FIJ-855` | Informativo / Error Controlado | `"No se encontraron archivos adjuntos disponibles para descargar en esta cotización."` | Solicitud de descarga `.zip` sobre un expediente sin adjuntos disponibles en el repositorio documental. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Contexto de Grilla y Selección en Columna ACCIÓN"]
        A(["🟢 Inicio: Gestor TDP visualiza fila en CONFIRMAR COTIZACIÓN"]) --> B{"¿Sesión activa y perfil TDP (SOD-FIJ-001)?"}
        B -- "Sesión caducada" --> C["🔴 Redirigir a Login: MSG-FIJ-791"]
        B -- "Perfil EECC / Sin permiso" --> D["🔴 Bloqueo de Acceso: MSG-FIJ-792"]
        B -- "Sí (Gestor TDP)" --> E{"¿Acción elegida en columna ACCIÓN?"}
    end

    subgraph S2 ["2. Auditoría Técnica en Modal DETALLE COTIZACIÓN"]
        E -- "Ver Detalle (btnVerDetalle)" --> F["Activar indicador spnDescargaZip y consultar 29 campos por código CL"]
        F --> G["Desplegar mdlDetalleCotizacion en solo lectura: CENTRAL OTRO OPERADOR (2), DATOS SISEGO (10), DATOS FORMULARIO COTIZACIÓN (17)"]
        G --> H["Gestor TDP audita parámetros, metrados y permisos (tolerando campos opcionales vacíos)"]
        H --> I["Pulsar Cerrar (btnCerrarDetalle) o tecla Escape"]
        I --> J["Cerrar modal conservando filtros y paginación de HU-FIJ-037"]
    end

    subgraph S3 ["3. Descarga de Evidencias Documentales (.zip)"]
        E -- "Descargar Documentos (btnDescargarZip)" --> K["Activar spnDescargaZip y verificar disponibilidad de adjuntos por código CL"]
        K --> L{"¿Existen adjuntos disponibles en repositorio?"}
        L -- "No" --> M["Mostrar notificación controlada MSG-FIJ-855 manteniendo la grilla activa"]
        L -- "Sí" --> N["Empaquetar y descargar archivo .zip con PERFIL, SISEGO COTIZADO y RUTAS (KMZ)"]
        N --> O["Desactivar spnDescargaZip y retornar control a la grilla"]
    end

    J --> P(["🟢 Fin: Expediente auditado, listo para dictamen en HU-FIJ-298"])
    O --> P
    M --> P
    C --> Q(["🔴 Fin: Sesión Expirada"])
    D --> R(["🔴 Fin: Acceso Denegado SoD"])
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado de Carga de Detalle:** Al pulsar `btnVerDetalle`, el sistema muestra el indicador `spnDescargaZip` y bloquea el fondo de la grilla mientras recupera los 29 campos del código `CL` seleccionado, evitando aperturas múltiples simultáneas.
* **Estado Modal Abierto (`mdlDetalleCotizacion`):** Presenta el diálogo modal centrado con título literal `DETALLE COTIZACIÓN`, tres secciones apiladas verticalmente con sus respectivos encabezados (`CENTRAL OTRO OPERADOR` en 2 columnas, `DATOS SISEGO` en 3 columnas y `DATOS FORMULARIO COTIZACIÓN` en 2 columnas), desplazamiento vertical interno para pantallas compactas y el botón de cierre `"Cerrar"` (`btnCerrarDetalle`) al pie. Todos los valores se presentan como etiquetas de solo lectura, normalizando las etiquetas As-Is (`NOMBRE ESTACIÓN / CÓDIGO ÚNICO`, `METRO TENDIDO SUBTERRÁNEO` y `COMENTARIO`).
* **Estado de Cierre Limpio:** Al accionar `"Cerrar"` (`btnCerrarDetalle`) o la tecla `Escape`, el modal desaparece inmediatamente devolviendo el control exacto a la fila y página vigente de `HU-FIJ-037`, sin disparar peticiones de escritura ni re-consultar la tabla.
* **Estado Descargando Paquete `.zip`:** Al accionar `btnDescargarZip`, se activa `spnDescargaZip` sobre el control de descarga para prevenir pulsaciones repetidas mientras se empaquetan `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)` y se entrega la descarga directa al navegador.
* **Estado Sin Adjuntos Disponibles:** Cuando el expediente no cuenta con archivos disponibles en el repositorio, se desactiva `spnDescargaZip` y se muestra la notificación `tstNotificacionAlerta` con `MSG-FIJ-855`, preservando intacta la grilla.
* **Estado Sesión Expirada / Bloqueo SoD:** Interrumpe la solicitud mostrando `MSG-FIJ-791` (redirigiendo a autenticación) o `MSG-FIJ-792` (denegando acceso a perfiles EECC o sin permisos).

---

## 7. Escenarios Operativos de Referencia

1. **Auditoría Técnica Integral antes de Confirmar:** Un Gestor TDP (`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`) localiza en `CONFIRMAR COTIZACIÓN` la fila `CL-487642` (`DOMINION`, `AREQUIPA`), acciona `btnVerDetalle`, revisa las 3 secciones en `mdlDetalleCotizacion` (`NODO OTRO OPERADOR? = NO`, `TIPO DISEÑO = CREACIÓN NAP`, `DURACIÓN = 75`, `NOMBRE EBC = VALLECITO_AREQUIPA`, `METRO TENDIDO AÉREO = 700`, `METRO TENDIDO SUBTERRÁNEO = 500`, `CANT. POSTES NUEVOS = 3`, `CANT. APERTURA CÁMARA = 5`, `REQUIERE SEIA = SI`, `REQUIERE APROB. MML MTC = SI`, `REQUIERE APROB. INC. = NO`), pulsa `"Cerrar"` y luego pulsa `btnDescargarZip` para revisar localmente el archivo `.zip` con `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)` antes de confirmar hacia Web Smart (`HU-FIJ-298`).
2. **Detección de Inconsistencia Documental para Rechazo Motivado:** Un Especialista de Operaciones PEX (`TERRITORIO_PEX_HFC_OPERACIONES`) descarga el paquete `.zip` y contrasta el trazado `RUTAS (KMZ)` contra los metrados declarados (`METRO TENDIDO AÉREO` y `METRO CANALIZACIÓN`) en `mdlDetalleCotizacion`; al detectar una discrepancia, cierra el modal y procede al rechazo con observación obligatoria en `HU-FIJ-298`.
3. **Contingencia por Ausencia de Adjuntos:** El Gestor TDP acciona `btnDescargarZip` en una cotización histórica cuyos archivos no figuran en el repositorio documental; el sistema mantiene estable la bandeja y presenta el aviso `MSG-FIJ-855`.
4. **Intento de Acceso por Usuario EECC (`SOD-FIJ-001`):** Un usuario de contrata (`TERRITORIO_INGENIERIA_CONTRATAS`) intenta invocar directamente la consulta de detalle o descarga `.zip` de la bandeja de validación; el sistema bloquea la petición devolviendo `MSG-FIJ-792`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-297 @cotizacion @confirmar_cotizacion @auditoria_detalle
Característica: Auditoría Técnica en Modal DETALLE COTIZACIÓN y Descarga de Evidencias ZIP en Confirmar Cotización
  Como Gestor de Integratel (TDP) autorizado
  Quiero inspeccionar los 29 campos de solo lectura del modal DETALLE COTIZACIÓN y descargar en .zip los 3 sustentos de la EECC
  Para auditar técnica y documentalmente cada cotización antes de confirmarla hacia Web Smart o rechazarla con observación

  @smoke @happy_path
  Escenario: Visualización de los 29 campos en DETALLE COTIZACIÓN y descarga exitosa del paquete ZIP
    Dado que el Gestor TDP con scope "fija:cotizacion_sisego:validate" visualiza la cotización "CL-441180" en "CONFIRMAR COTIZACIÓN"
    Cuando pulsa "btnVerDetalle" en la columna "ACCIÓN"
    Entonces se abre "mdlDetalleCotizacion" en modo solo lectura con las 3 secciones exactas: "CENTRAL OTRO OPERADOR" (2 campos), "DATOS SISEGO" (10 campos) y "DATOS FORMULARIO COTIZACIÓN" (17 campos)
    Y tolera atributos opcionales vacíos como "NODO OTRO OPERADOR", "OPERADOR" o "COMENTARIO" sin errores de interfaz
    Cuando pulsa "btnDescargarZip" en la columna "ACCIÓN"
    Entonces el sistema descarga un archivo comprimido ".zip" que contiene "PERFIL", "SISEGO COTIZADO" y "RUTAS (KMZ)".

  @negative @validation
  Escenario: Notificación controlada cuando la cotización no posee archivos adjuntos disponibles para descarga ZIP
    Dado que el Gestor TDP selecciona una cotización cuyos archivos no están disponibles en el repositorio documental
    Cuando pulsa "btnDescargarZip"
    Entonces el sistema mantiene la grilla activa sin errores no controlados
    Y despliega el mensaje informativo "MSG-FIJ-855": "No se encontraron archivos adjuntos disponibles para descargar en esta cotización."

  @negative @business_rule
  Escenario: Bloqueo de descarga documental y consulta de detalle para perfil EECC (SOD-FIJ-001)
    Dado que un usuario EECC intenta invocar directamente el endpoint de detalle o descarga ZIP de la bandeja de validación
    Cuando el servidor evalúa el token OAuth2 y el claim "custom:tipo_actor"
    Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-792".

  @negative @security
  Escenario: Bloqueo por sesión expirada al abrir detalle técnico o descargar evidencias ZIP
    Dado que el Gestor TDP tiene su sesión autenticada caducada en "CONFIRMAR COTIZACIÓN"
    Cuando acciona "btnVerDetalle" o "btnDescargarZip"
    Entonces el sistema interrumpe la solicitud con HTTP 401 Unauthorized y muestra "MSG-FIJ-791".

  @alternative @cancel
  Escenario: Cierre del modal DETALLE COTIZACIÓN preservando filtros y paginación de la grilla
    Dado que el Gestor TDP tiene abierto "mdlDetalleCotizacion" sobre una grilla previamente filtrada
    Cuando pulsa el botón "Cerrar" ("btnCerrarDetalle")
    Entonces el modal se cierra sin ejecutar cambios en servidor
    Y la grilla mantiene exactamente los mismos filtros activos y la página actual.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Modal de Solo Lectura `"DETALLE COTIZACIÓN"` (3 Secciones / 29 Campos)
![Modal DETALLE COTIZACIÓN - 3 Secciones y 29 Campos](assets/Detalle%20cotizaci%C3%B3n.png)

* **Hallazgos Corroborados en la Evidencia:**
  * Estructura exacta en **3 paneles seccionales** de solo lectura superpuestos sobre la grilla `CONFIRMAR COTIZACIÓN`:
    * `CENTRAL OTRO OPERADOR` (2 campos en 2 columnas: `NODO OTRO OPERADOR?: NO`, `NODO OTRO OPERADOR:` vacío).
    * `DATOS SISEGO` (10 campos en 3 columnas: `OPERADOR:` vacío, `TIPO DISEÑO: CREACIÓN NAP`, `TIPO ENLACE: TDP - CLIENTE`, `ACCESO CLIENTE: AEREO`, `TENDIDO EXTERNO: MIXTO`, `DURACIÓN: 75`, `NOMBRE ESTUDIO: ESTUDIO FO PRINCIPAL`, `TIPO CLIENTE: EDIFICIO MONOCLIENTE`, `CLASIFICACIÓN: ESTUDIO ESPECIAL GRIS`, `NOMBRE EBC: VALLECITO_AREQUIPA`).
    * `DATOS FORMULARIO COTIZACIÓN` (17 campos en 2 columnas: `NODO PRINCIPAL: ARAR-AREQUIPA PRX`, `NODO RESPALDO: ARAR-AREQUIPA PRX`, `FACILIDADES DE RED: AR00259`, `CANT. CTO: 1`, `NOMBRE ESTACIÓN / CÓDIGO UNICO: VALLECITO - AR00259`, `TIPO ESTACIÓN: EBC`, `METRO TENDIDO AÉREO: 700`, `METRO TENDIDO SUBTERRANEO: 500`, `METRO CANALIZACIÓN: 0`, `CANT. CÁMARAS NUEVAS: 0`, `CANT. POSTES NUEVOS: 3`, `CANT. POSTES APOYO: 0`, `CANT. APERTURA CÁMARA: 5`, `REQUIERE SEIA: SI`, `REQUIERE APROB. MML MTC: SI`, `REQUIERE APROB. INC.: NO`, `COMENTARIO.:` vacío).
  * Tolerancia comprobada ante campos opcionales vacíos (`NODO OTRO OPERADOR`, `OPERADOR`, `COMENTARIO`).
  * Presencia de los 4 controles operativos en la columna `ACCIÓN` de la grilla posterior (incluyendo disparador de consulta de detalle y descarga de documentos).
  * Normalización ortográfica To-Be identificada: `NOMBRE ESTACIÓN / CÓDIGO UNICO` → `NOMBRE ESTACIÓN / CÓDIGO ÚNICO`, `METRO TENDIDO SUBTERRANEO` → `METRO TENDIDO SUBTERRÁNEO` y `COMENTARIO.:` → `COMENTARIO`.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC), `HU-FIJ-037` (Carga inicial automática, filtros y grilla de 12 columnas de `CONFIRMAR COTIZACIÓN` donde residen `btnVerDetalle` y `btnDescargarZip`).
* **Historias Relacionadas:** `HU-FIJ-034` (Formulario de Cotización Individual donde la EECC registra los datos y adjunta `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`), `HU-FIJ-298` (Dictamen de Confirmación hacia Web Smart y Rechazo con observación como rollback a `PDT COTIZACIÓN`).
* **Flujo Origen y Upstream:** [cotizacion-bandeja_validacion_cotizacion_sisegos.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md) y [bandeja_cotizacion_pin_sisego.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso exclusivo Integratel TDP (7 perfiles SSOT) y exclusión mandatoria EECC (`SOD-FIJ-001`) documentados en la Sección 3.
- [x] Estructura exacta de 3 secciones y 29 campos de solo lectura del modal `"DETALLE COTIZACIÓN"` corroborada contra evidencia visual real.
- [x] Empaquetado íntegro `.zip` de los 3 sustentos (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`) y notificación controlada `MSG-FIJ-855` documentados sin invadir `HU-FIJ-037` ni `HU-FIJ-298`.
- [x] Cero referencias a entidades físicas de almacenamiento, sintaxis técnica ni detalles estéticos o colores de interfaz.
- [x] Cero rutas absolutas; evidencia visual enlazada de forma 100% relativa (`assets/Detalle%20cotizaci%C3%B3n.png`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-297` a partir de `HU-FIJ-297-input.md`, flujo `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION` y evidencia corroborada (`Detalle cotización.png`). |
