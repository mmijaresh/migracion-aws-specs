# Dominio de Negocio: Site (Sites Inventory / Plan de Obras)

> **Dominio Predeterminado (HU Piloto):** `Site`  
> **Prefijo Oficial de Reglas:** `RN-SIT-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-SIT-XXX` (Contexto Site)  
> **Microservicio Destino en AWS:** `ms-sitios-inventory`  
> **Nota de Gobernanza:** Este dominio se utiliza como piloto predeterminado para `HU-PO-001`. En las próximas semanas se ajustará según el mapa oficial de dominios corporativos.

---

## 1. Alcance y Contexto del Dominio Site

El dominio **Site** administra el inventario físico y lógico de estaciones base de telecomunicaciones, torres, antenas, enlaces y predios de red. Gobierna el ciclo de vida completo de la infraestructura:
- Alta y catalogación de nuevos sitios.
- Modificación y reconfiguración de atributos técnicos.
- Solicitudes de baja temporal por reubicación geográfica.
- Desmontaje y baja definitiva de estaciones.

### 1.1 Contexto del Sistema Origen (As-Is Legacy)
* **Sistema de Origen:** Sites Inventory / Plan de Obras (`SIT-INV` / `PDO`).
* **Área Operativa:** Operaciones de Red / Infraestructura (INTEGRATEL).
* **Usuarios Clave:** Gestores de desmontaje, Comités de revisión técnica y financiera, Analistas de Búsqueda y Saneamiento.
* **Comportamiento As-Is:** Aplicación web monolítica con formularios modales para tramitar solicitudes de baja, validando la titularidad del operador (`TDP`) y forzando la carga de sustentos técnicos en archivos adjuntos de hasta 10 MB.

### 1.2 Término clave: Código Único
* **Definición:** Identificador oficial y único de un sitio en el inventario (`Código Único`).
* **Formato oficial:** 2 letras correspondientes al departamento geográfico + 5 dígitos numéricos (ej: `LA00123`).
* **Uso:** Campo obligatorio en formularios y en todos los flujos de búsqueda y auditoría. Validar formato y unicidad contra `ms-sitios-inventory`.

---

## 2. Catálogo Oficial de Reglas de Negocio (`RN-SIT`)

Estas reglas son la **Fuente Única de Verdad** para el dominio Site. Ninguna historia o microservicio debe contradecir o reinventar estas condiciones:

### `RN-SIT-001`: Estados permitidos para Baja de Site
* **Descripción:** Solo los sitios cuyo estado actual sea `ACTIVO` o `SUSPENDIDO` pueden ser objeto de solicitud de baja. Sitios en estado `INACTIVO`, `DADO_DE_BAJA` o `EN_MIGRACION` bloquean inmediatamente el flujo.
* **Tipo / Severidad:** Bloqueante funcional (UI y Backend).
* **Mensaje Asociado:** `MSG-ERR-010`.

### `RN-SIT-002`: Validación de Titularidad y Propietario del Servicio
* **Descripción:** El propietario del servicio del sitio debe ser estrictamente `TDP` (Telefónica / Operador Titular). Si pertenece a un operador tercero sin convenio activo, la solicitud de baja queda bloqueada.
* **Tipo / Severidad:** Bloqueante funcional.
* **Mensaje Asociado:** `MSG-ERR-011` / `MSG-ERR-010`.

### `RN-SIT-003`: Sustento Técnico Obligatorio para Reubicación
* **Descripción:** Al solicitar la baja bajo la casuística de reubicación, la carga del archivo de sustento técnico es estrictamente obligatoria.
  * Formatos permitidos: `.pdf, .doc, .docx, .xls, .xlsx`.
  * Tamaño máximo: **10 MB** (10,485,760 bytes).
* **Tipo / Severidad:** Validación obligatoria de formulario y backend.
* **Mensaje Asociado:** `MSG-ERR-012`.

### `RN-SIT-004`: Inoperatividad Automática por Reubicación
* **Descripción:** Al activar la casilla o switch de "Reubicación", la *Operatividad Global* del sitio pasa automáticamente a `INOPERATIVO` en la solicitud y en el registro resultante.
* **Tipo / Severidad:** Regla de transición de estado automática.
* **Mensaje Asociado:** N/A (Comportamiento de sistema).

---

## 3. Catálogo de Mensajes del Dominio Site

### 3.1 Mensajes de Éxito (`MSG-SUC`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-SUC-010`** | `El sitio {sitio_id} - {nombre_sitio} ha sido dado de baja correctamente.` | Confirmación de requerimiento registrado con código correlativo generado. |

### 3.2 Mensajes de Error y Validación (`MSG-ERR`)
| Código | Texto Oficial del Mensaje | Regla Asociada |
| :--- | :--- | :---: |
| **`MSG-ERR-010`** | `El sitio seleccionado no se encuentra en un estado válido para realizar la baja o el propietario no corresponde a TDP.` | `RN-SIT-001` / `RN-SIT-002` |
| **`MSG-ERR-011`** | `No es posible dar de baja el sitio {sitio_id} porque mantiene servicios activos de terceros.` | `RN-SIT-002` |
| **`MSG-ERR-012`** | `El sustento de reubicación es obligatorio y debe cumplir con las extensiones permitidas (máx. 10MB).` | `RN-SIT-003` |
| **`MSG-ERR-040`** | `El sitio con código {codigo} no fue encontrado en el inventario activo.` | Validación de búsqueda |

### 3.3 Mensajes de Confirmación Modal (`MSG-CNF`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-CNF-010`** | `¿Está seguro de que desea dar de baja el sitio {nombre_sitio}? Esta acción suspenderá su operación.` | Modal previo a ejecutar el submit de baja. |
