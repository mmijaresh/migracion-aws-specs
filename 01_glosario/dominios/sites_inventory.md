# Dominio de Negocio: Sites Inventory (sites_inventory)

> **Identificador Canónico de Dominio:** `sites_inventory` (Alias compatible: `site`)  
> **Prefijo Oficial de Reglas:** `RN-SIT-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-SIT-XXX` / `MSG-ERR-XXX`  
> **Prefijo Oficial de Historias:** `HU-SIT-XXX`  
> **Microservicio Destino en AWS:** `ms-sitios-inventory`  
> **Flujos Oficiales de Referencia:**  
> - [`02_contexto/flujos/sites_inventory/baja_sitio_sin_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_sin_reubicacion.md) (`FLUJO-SIT-BAJA-NR`)  
> - [`02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md) (`FLUJO-SIT-BAJA-R`)  
> - [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`)  
> **Catálogo de Reglas Formales:** [`01_glosario/reglas_negocio/sites_inventory.md`](../reglas_negocio/sites_inventory.md)

---

## 1. Alcance y Contexto del Dominio

El dominio **Sites Inventory (`sites_inventory`)** administra el inventario físico, legal y lógico de estaciones base de telecomunicaciones, torres, antenas, enlaces de microondas y predios de red. Gobierna tres grandes macroprocesos:
1. **Búsqueda y Saneamiento (B&S):** Adquisición, evaluación técnica, ingeniería, contratos, licencias, energía e implementación de nuevos sitios móviles y fijos a través de 8 fases operativas.
2. **Baja de Sitio con Reubicación (R):** Desmantelamiento coordinado de estaciones que originan automáticamente un nuevo requerimiento de alta (candidato) en B&S para salvaguardar la cobertura.
3. **Baja de Sitio sin Reubicación (NR):** Desmontaje físico, recuperación de equipamiento y cierre contable de sitios no requeridos.

---

## 2. Glosario Oficial de Términos del Dominio

### 2.1 Identificadores y Códigos Maestros
* **`Código Único (C.U.)`:** Identificador oficial y único de un sitio en el inventario activo. Formato estructurado: 2 letras del departamento geográfico + 5 dígitos numéricos (ej: `SM00639`, `LA00123`). Se genera automáticamente tras la aprobación de la etapa de Gestión de Búsqueda en B&S.
* **`Cod. Seguimiento`:** Código alfanumérico agrupador asignado a un candidato de sitio para todas las operaciones técnicas del Torrero. Taxonomía: `[Prefijo]-[TipoAdquisición]-[Año&Mes]-[ID]-[N°Candidato]` (ej: `CSA-TOR-COLO-202608-105-1`).
* **`CSA`:** Prefijo del Código de Seguimiento aplicado a proyectos del Plan Móvil (Plan de Obras, Regulatorio).
* **`CSR`:** Prefijo del Código de Seguimiento aplicado exclusivamente al Plan de Reubicaciones originadas desde una Baja R.
* **`Sufijo _REEM`:** Nomenclatura obligatoria asignada al nuevo Código Único de una estación reubicada para preservar la trazabilidad del sitio anterior (ej: `SM00681 — REP_SAN_FERNANDO_REEM`).

### 2.2 Modalidades de Infraestructura y Clasificación
* **`TOR-COLO (Coubicación)`:** Tipo de adquisición donde el operador instala equipos en una torre o infraestructura existente propiedad de un tercero o torrero. Plazo contractual estándar: **5 años**.
* **`TOR-NUEVO (BTS / Construcción Nueva)`:** Tipo de adquisición que implica la construcción desde cero de una nueva estructura soportante. Plazo contractual estándar: **10 años**.
* **`Greenfield`:** Clasificación de torre emplazada a nivel de terreno natural. Exige obligatoriamente `Altura de Edificio = 0`.
* **`Rooftop`:** Clasificación de torre emplazada sobre la azotea o losa de una edificación existente. Exige `Altura de Edificio > 0`.
* **`Torrero`:** Empresa colaboradora o proveedora de infraestructura pasiva responsable de la gestión de búsqueda, proyecto, licencias, obra y energía del candidato.

### 2.3 Documentos Técnicos, Legales y Administrativos
* **`FVT / TSS (Ficha de Validación Técnica / Technical Site Survey)`:** Estudio topográfico y técnico de campo cargado por el Torrero para validar la viabilidad del candidato.
* **`FUIT (Formulario Único de Trámite)`:** Formulario administrativo obligatorio ante entidades municipales para la autorización de instalación de infraestructura.
* **`D.J. (Declaración Jurada)`:** Documento legal obligatorio suscrito para la gestión administrativa del sitio.
* **`LPE (Licencia de Planta Externa / Entrega de Obra)`:** Documento formal de entrega física de obra civil y electromecánica emitido al culminar la construcción.
* **`Reportes AC / DC`:** Informes técnicos independientes de suministro eléctrico en Corriente Alterna (empresa distribuidora) y Corriente Continua (rectificadores y bancos de baterías).
* **`Acta de Aceptación`:** Documento de conformidad técnica suscrito por el Torrero y Gestores TDP previo a la energización final.
* **`Carta de Inicio`:** Autorización formal de encendido y operación de equipos en la estación.
* **`P.E.S. (Puesta en Servicio)`:** Fecha hito mandatoria registrada por el Gestor TDP que formaliza la entrada en producción del sitio y concluye la fase de Implementación.

---

## 3. Catálogo de Mensajes

### 3.1 Mensajes de Éxito (`MSG-SUC`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-SIT-SUC-001`** | `El Código Único {nombre_estacion} ha sido registrado exitosamente.` | Confirmación de registro exitoso de nuevo código único desde formulario manual (homologa MSG-SUC-001 del brief). |
| **`MSG-SIT-SUC-010`** | `El sitio {sitio_id} - {nombre_sitio} ha sido dado de baja correctamente.` | Confirmación de requerimiento registrado con código correlativo generado. |

### 3.2 Mensajes de Error y Validación (`MSG-ERR`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :---: |
| **`MSG-SIT-ERR-001`** | `El departamento {nombre_departamento} no existe en el maestro de departamentos.` | Validacion backend |
| **`MSG-SIT-ERR-002`** | `No fue posible recuperar la información del inventario de sitios. Por favor, intente nuevamente.` | Error general de recuperacion de datos |
| **`MSG-SIT-ERR-003`** | `El sustento de reubicación es obligatorio y debe cumplir con las extensiones permitidas (máx. 10MB).` | Archivo obligatorio y peso maximo |
| **`MSG-SIT-ERR-004`** | `El sitio con Código Único {codigo_unico} no existe o no se encuentra disponible en el inventario.` | Validación al consultar por URL o buscar un sitio inexistente en la ficha de detalle (homologa MSG-ERR-SIT-001). |
| **`MSG-SIT-ERR-005`** | `Existen campos obligatorios pendientes de completar. Por favor revise las pestañas del formulario.` | Error de validación al presionar GUARDAR con campos obligatorios vacíos en cualquiera de las 3 pestañas (homologa MSG-ERR-001 del brief). |
| **`MSG-SIT-ERR-006`** | `El formato de coordenadas es inválido. Use formato decimal con punto (.) ej. -12.345678.` | Error de formato al ingresar coordenadas con comas u otros caracteres inválidos (homologa MSG-ERR-002 del brief). |
| **`MSG-SIT-ERR-007`** | `El nombre de estación o código único ya se encuentra registrado en el inventario.` | Validación de unicidad backend al intentar guardar una estación con nombre o código existente (homologa MSG-ERR-003 del brief). |

### 3.3 Mensajes de Confirmación Modal (`MSG-CNF`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-SIT-CNF-010`** | `¿Está seguro de que desea dar de baja el sitio {nombre_sitio}? Esta acción suspenderá su operación.` | Modal previo a ejecutar el submit de baja. |

### 3.4 Mensajes informativos (`MSG-INF`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-SIT-INF-001`** | `No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados.` | Cuando no se encontraron sitios que coincidan con los criterios de búsqueda seleccionados. |
| **`MSG-SIT-INF-002`** | `Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve.` | Cuando se ha iniciado la generación del archivo solicitado. |
| **`MSG-SIT-INF-003`** | `No se registran actividades u órdenes de trabajo asociadas a este sitio.` | Visualización en pestaña Actividades cuando no existen intervenciones históricas (homologa MSG-INF-SIT-002). |
| **`MSG-SIT-INF-004`** | `Cargando información técnica del sitio...` | Indicador visual de progreso (spinner) durante la recuperación asíncrona de datos desde el microservicio. |

## 3. Catálogo Oficial de Mensajes (`MSG-SIT` / `MSG-ERR`)

### 3.1 Mensajes de Validación y Error (`MSG-ERR` / `MSG-SIT`)
| Código | Tipo | Texto Oficial del Mensaje | Regla Asociada | Contexto Operativo |
| :--- | :---: | :--- | :---: | :--- |
| `MSG-ERR-010` | Error | `El sitio seleccionado no se encuentra en un estado válido (Activo/Suspendido) para solicitar la baja.` | `RN-SIT-001` | Formulario Solicitud de Baja |
| `MSG-ERR-011` | Error | `No es posible tramitar la baja del sitio porque el operador titular no corresponde a TDP.` | `RN-SIT-002` | Validación de Titularidad |
| `MSG-ERR-012` | Error | `El sustento de baja es obligatorio y debe cumplir con los formatos admitidos (.pdf, .doc, .xlsx) hasta 10 MB.` | `RN-SIT-003` | Carga documental |
| `MSG-SIT-013` | Error | `Debe registrar una Fecha de Puesta en Servicio (P.E.S.) válida para finalizar la implementación.` | `RN-SIT-015` | Validación Carta de Inicio |
| `MSG-SIT-014` | Alerta | `La solicitud no cuenta con la aprobación unánime del Comité Evaluador; no se puede proceder al desmontaje.` | `RN-SIT-011` | Compuerta Comité Baja NR |
| `MSG-SIT-017` | Error | `Para clasificación Greenfield la altura de edificio debe ser 0. Para Rooftop debe ser mayor a 0.` | `RN-SIT-017` | Formulario Gestión de Búsqueda |
| `MSG-SIT-021` | Error | `No se puede cargar el Acta de Aceptación; se requiere la aprobación independiente de Energía AC y DC.` | `RN-SIT-021` | Gestión de Energía |
| `MSG-SIT-022` | Error | `La gestión de rentas se encuentra bloqueada hasta que el sitio alcance el estado Finalizado Implementación.` | `RN-SIT-022` | Módulo de Contratos y Rentas |

### 3.2 Mensajes de Éxito (`MSG-SUC`)
| Código | Tipo | Texto Oficial del Mensaje | Contexto Operativo |
| :--- | :---: | :--- | :--- |
| `MSG-SUC-010` | Éxito | `Req. alta atendido, se atendió la baja sitio exitosamente.` | Cierre de Desmontaje (Gestor de Desmontaje) |
| `MSG-SUC-011` | Éxito | `Requerimiento de Alta creado automáticamente a partir de la Baja R con código {cod_req}.` | Aprobación de Comité de Revisión |
| `MSG-SUC-012` | Éxito | `El sitio {codigo_unico} ha finalizado su implementación y ha sido puesto en servicio (P.E.S.).` | Registro de Fecha P.E.S. por Gestor TDP |
