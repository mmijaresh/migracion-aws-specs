# Dominio de Negocio: Sites Inventory
 
> **Prefijo Oficial de Reglas:** `RN-SIT-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-SIT-XXX` (Contexto Site) 

---

## 1. Alcance y Contexto del Dominio Site

El dominio **Sites Inventory** administra el inventario físico y lógico de estaciones base de telecomunicaciones, torres, antenas, enlaces y predios de red. Gobierna el ciclo de vida completo de la infraestructura:
- Alta y catalogación de nuevos sitios.
- Modificación y reconfiguración de atributos técnicos.
- Inventario de celdas asociadas a un código único.

### 1.1 Contexto del Sistema Origen (As-Is Legacy)
* **Sistema de Origen:** Sites Inventory / Hublean (`SITES INVENTORY` / `HUBLEAN`).
* **Área Operativa:** Operaciones (INTEGRATEL).
* **Usuarios Clave:** Gestores de operaciones, Gestor implementacion, Gestor Proyecto, Gestor Energia, Gestor Despliegue, Gestor Reubicador, Gestor Contratos, Gestor Legal, Contratista, Torrero.
* **Comportamiento As-Is:** Aplicación web SPA con formularios modales para gestion de alta y baja de sitios de tipos estacion como: EBC, HBTS, CATV, CAV, ERMO, URA,LOCAL, PASIVO, RFO. Asi como la gestion de celdas asociadas a un código único para la generacion de fichas tecnicas para el MTC.

## Información del sitio identificada

Entre los atributos se encuentran:

- dirección;
- tipo de torre;
- propietarios;
- indicador de instalación pública;
- quién instaló la torre;
- si el sitio/torre es propiedad de Integratel;
- datos de infraestructura;
- información relacionada al inventario.


## Formas de creación de un sitio

Se identificaron dos vías principales.

### A. Creación manual

El usuario selecciona la acción de crear sitio.

Se muestra un formulario con varios campos obligatorios.

El formulario debe contemplar:

- obligatoriedad;
- validaciones por campo;
- validaciones cruzadas;
- reglas de negocio;
- mensajes de error oficiales;
- persistencia del sitio;
- auditoría.

### B. Creación derivada de Búsqueda y Saneamiento

Existe un proceso previo denominado **Búsqueda y Saneamiento**.

El proceso parte de un requerimiento.

Un gestor/representante de Integratel registra la solicitud para nuevos sitios o para regularización/saneamiento.

El requerimiento se asigna a una contrata/torrero.

El proceso genera un código de seguimiento.

El flujo puede pasar por etapas antes de completar la creación/inventario definitivo del sitio.

## Conceptos asociados

- requerimiento;
- código de seguimiento;
- contratista;
- torrero;
- TSS;
- FVT;
- Código Único de Sitio;
- altas;
- bajas;
- NR/R;
- saneamiento;
- inventario;
- mantenimiento.

## Módulos SiteInventory

La partición funcional incluye:

1. Códigos Únicos.
2. Búsqueda y Saneamiento.
3. Cell Inventory / Inventario celdas.
4. Baja de sitios.
5. Mantenimiento.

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



