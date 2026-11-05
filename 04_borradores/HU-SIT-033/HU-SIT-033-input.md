---
id: HU-SIT-033
title: Edición Individual de Parámetros de Celda en Cell Inventory
epic: Gestión y Consulta Individual de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-089
  - RN-SIT-161
  - RN-SIT-162
  - RN-SIT-163
  - RN-SIT-164
  - RN-SIT-165
  - RN-SIT-166
  - RN-SIT-167
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-12  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en el borrador funcional o verificada en la evidencia visual As-Is.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, parámetros por homologar o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-033`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory` tras el bloque de cargas masivas HU-SIT-014 a HU-SIT-032).*
- **Título de la Historia:** Edición Individual de Parámetros de Celda en Cell Inventory.  
  *(✅ Título descriptivo oficial alineado al requerimiento funcional).*
- **Sistema Origen (Legacy):** Sites Inventory (Front-end SPA / Plan de Obras / Hublean).  
  *(✅ Identificado en el contexto operativo y evidencias visuales As-Is).*
- **Módulo Funcional:** Cell Inventory / Gestión de Inventario de Celdas (`Sites Inventory / Cell Inventory / Edición Individual`).  
  *(✅ Módulo indicado en el borrador funcional).*
- **Rol de Usuario (Como):** Editor de Celdas (usuario interno de Integratel / Telefónica / TDP con rol operativo o técnico de Radiofrecuencia que posea el permiso explícito asignado `"Editar celdas"` / scope `Editar Celdas` en Sites Inventory).  
  *(✅ Rol y alcance confirmado por el funcional: Las empresas colaboradoras, contratistas y torreras externas NO tienen permisos ni accesos para editar información a menos que haya sido información original que ellos mismos hayan cargado, como en el proceso de Búsqueda & Saneamiento. En resumen, no pueden editar Códigos Únicos, celdas, usuarios, roles y accesos, ni realizar actualizaciones masivas).*
- **Acción / Necesidad (Quiero):** Poder acceder a la opción de edición individual desde la grilla principal de Cell Inventory, abrir una ventana modal con la información actual precargada de la celda seleccionada, modificar sus atributos técnicos, de radiofrecuencia, infraestructura física y estado de servicio, y guardar los cambios de forma atómica.  
  *(✅ Enunciado provisto por el analista).*
- **Valor / Beneficio (Para):** Mantener actualizado el inventario técnico de las celdas de la red móvil corporativa, garantizando la integridad de datos con los catálogos maestros y el Código Único del sitio portante, y asegurando la correcta asignación de parámetros operativos sin afectar otras celdas asociadas al nodo.  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la operación diaria de telecomunicaciones, los parámetros de configuración técnica de las celdas móviles (azimut, inclinaciones mecánicas y eléctricas, potencia de radiación, portadoras, identificadores lógicos/físicos y hardware de antenas/equipos) cambian con frecuencia por actividades de optimización de cobertura, mantenimiento preventivo/correctivo o reconfiguración de red. Se requiere una interfaz ágil, reactiva e intuitiva que permita actualizar individualmente una celda específica sin recurrir al proceso de importación masiva por archivo CSV.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma Sites Inventory con credenciales válidas y rol operativo asignado.
  2. En el menú de navegación lateral izquierdo (sidebar), despliega la sección **"CELL INVENTORY"** e ingresa a la vista principal del listado general de celdas (`HU-SIT-013`).
  3. El usuario utiliza los filtros superiores (búsqueda rápida por Celda, Código Único o filtros avanzados desplegados vía "+ MÁS") para localizar la celda que requiere modificar.

- **Flujo Operativo Paso a Paso (As-Is) (✅ Entregado):**  
  1. En la tabla de resultados de Cell Inventory, el usuario ubica el registro de la celda deseada.
  2. En la primera columna ("Acción"), hace clic sobre el botón de menú contextual (ícono de tres puntos verticales `⋮`).
  3. El sistema despliega un menú flotante contextual (popover) con dos opciones: *"Editar celda"* y *"Ver Log"*.
  4. El usuario selecciona la opción *"Editar celda"* (ícono de lápiz).
  5. Se abre una ventana modal emergente con el título `EDITAR CELDA {código_celda}` (ejemplo observado: `EDITAR CELDA C000193381`) y un botón de cierre `(X)` en la esquina superior derecha.
  6. La modal carga asíncronamente todos los valores actuales de la celda distribuidos en un formulario con controles interactivos (switches, inputs numéricos, selectores de catálogos y selector de fecha calendario).
  7. El usuario realiza los ajustes requeridos sobre los campos editables del formulario.
  8. Al finalizar la edición, hace clic en el botón de acción primario `"GUARDAR"` (ubicado en la esquina inferior derecha con ícono de disquete).
  9. El sistema valida los datos en frontend y backend: si son consistentes con las reglas de negocio, procesa la actualización atómica (`RN-SIT-167`), cierra la modal y muestra una notificación superior (toast verde con checkmark) con el mensaje oficial: *"La celda se ha actualizado correctamente."* (`MSG-SIT-SUC-012`).
  10. La grilla del listado de celdas refresca automáticamente sus datos reflejando los nuevos valores persistidos.

- **Paso posterior en la operación (✅ Entregado):**  
  La modificación queda formalmente persistida en la base de datos de inventario y se genera un registro cronológico inmutable en la bitácora de auditoría de cambios (accesible posteriormente mediante la opción *"Ver Log"* de la celda - `RN-SIT-090`).

- **Premisas de Estado Operativo y Seguridad (✅ Entregado):**  
  - El usuario debe poseer el permiso explícito de edición de celdas (`RN-SIT-161`). Si carece de él, el sistema bloquea preventivamente la acción antes de abrir la modal o deniega la solicitud en backend con estado `HTTP 403 Forbidden` (`MSG-SIT-ERR-114`).
  - **Restricción de Edición para Empresas Colaboradoras (`RN-SIT-005`):** Las empresas colaboradoras (contratistas, proveedores y torreras externas) no tienen permisos ni accesos para editar celdas bajo ninguna circunstancia (ni individual ni masivamente), sin importar la titularidad del sitio portante. Su permiso de edición se circunscribe exclusivamente a la información original que ellos mismos hayan cargado en procesos específicos como Búsqueda & Saneamiento. No pueden editar Códigos Únicos, celdas, usuarios, roles y accesos, ni realizar actualizaciones masivas.
  - La celda editada debe mantener en todo momento una relación válida y activa con un Código Único del inventario (`RN-SIT-162`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles de la Grilla de Origen (Punto de Invocación - Cell Inventory)

| Componente / Control | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador / As-Is | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Menú Contextual `Acción`** | Botón Popover (Ícono `⋮`) | **Sí** | Ubicado en la primera columna de la grilla de celdas. Al hacer clic, despliega menú flotante con opciones *"Editar celda"* y *"Ver Log"*. | ✅ [Dato Entregado]. Comportamiento estándar de grilla. |
| **Opción "Editar celda"** | Ítem de Menú (Ícono lápiz) | **Sí** | Captura el identificador `codigo_celda` de la fila seleccionada y abre la modal de edición (`RN-SIT-089`). Requiere permiso RBAC `Editar celdas`. | ✅ [Dato Entregado]. Si carece de permiso, no se muestra o aparece deshabilitada. |
| **Opción "Ver Log"** | Ítem de Menú (Ícono reloj) | No | Abre la modal de bitácora histórica de cambios (`RN-SIT-090`). | ✅ [Dato Entregado]. |

---

### 3.2 Matriz Exhaustiva de Campos del Formulario Modal ("EDITAR CELDA {código_celda}")

La ventana modal presenta 26 campos técnicos y operativos estructurados en cuatro bloques funcionales (fieldsets semánticos):

#### Bloque A: Cabecera, Control Operativo e Identificación del Sitio

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento / Regla Visual As-Is | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Título Modal** | Cabecera / Texto estático | N/A | Presenta la etiqueta `EDITAR CELDA {código_celda}` (ej: `EDITAR CELDA C000193381`) y botón `X` de cierre rápido. | ✅ [Dato Entregado]. |
| **Estado de servicio** | Toggle Switch interactivo | **Sí** | Switch con etiqueta dinámica reactiva (`En Servicio` / `Fuera de Servicio`). Controla la operatividad del servicio celular de la celda. | ✅ [Dato Entregado]. Por defecto carga el estado persistido. |
| **Código único** | Lista desplegable (Select) | **Sí** | Selector conectado al maestro de Códigos Únicos (ej: `PI00399`). El código debe existir y estar activo en el inventario (`RN-SIT-162`). | ✅ [Dato Entregado]. Integridad referencial mandatoria. |
| **Nombre Nodo** | Input de texto libre | No | Texto descriptivo del nodo técnico de red (ej: `PI00399_MISKIMAYO`). Valida longitud máxima de 127 caracteres. | ✅ [Dato Entregado]. |
| **Código Cruce \*** | Input de texto | **Sí** | Campo de texto rotulado con asterisco obligatorio `*` (ej: código de cruce técnico). Longitud máxima de 31 caracteres. | ✅ [Dato Entregado]. Mandatorio en interfaz. |

#### Bloque B: Parámetros de Red, Tecnología y Frecuencia

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento / Regla Visual As-Is | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Sector Físico** | Input numérico entero | **Sí** | Número entero que identifica la posición física del sector en la torre (ej: `3`). No admite negativos ni decimales. | ✅ [Dato Entregado]. |
| **Sector Lógico** | Input numérico entero | No (Opcional) | Número entero del sector lógico configurado en la BBU (ej: `1`, `7`). Opcional; admite valor nulo o vacío en todas las tecnologías (`RN-SIT-165`). | ✅ [Confirmado por el Funcional]: Se permite valor nulo/vacío; no existe relación de dependencia estricta entre el número colocado en los sectores y la tecnología. |
| **Banda Frecuencia** | Lista desplegable (Select) | **Sí** | Selector conectado al catálogo maestro de bandas homologadas (ej: `850`, `1900`, `AWS`, `700`, `2600`). 12 opciones oficiales. | ✅ [Dato Entregado]. Valida contra catálogo activo (`RN-SIT-163`). |
| **Tecnología** | Lista desplegable (Select) | **Sí** | Selector de tecnología de red: `1X`, `GSM`, `UMTS`, `LTE`, `CAMBIUM`, `NR`. Condiciona la obligatoriedad de otros campos (`RN-SIT-165`). | ✅ [Dato Entregado]. 6 valores oficiales en catálogo. |
| **Número Portadora \*** | Lista desplegable (Select) | **Sí** | Dropdown rotulado con asterisco `*`. Conectado al catálogo de 16 portadoras homologadas (ej: `L1`, `L2`, `C1`, `C2`, `N1`). | ✅ [Dato Entregado]. Obligatorio en interfaz. |
| **Eutran \*** | Input texto / numérico | **Sí** | Identificador de red de acceso de radio (E-UTRAN Cell Identifier). Rotulado con asterisco `*`. | ✅ [Dato Entregado]. Obligatorio en interfaz (crítico para LTE). |
| **Cell ID \*** | Input numérico entero | **Sí** | Identificador único de celda a nivel radioeléctrico (ej: `14506`). Rotulado con asterisco `*`. Numérico estricto. | ✅ [Dato Entregado]. |
| **Lac Tac \*** | Input numérico entero | **Sí** | Local Area Code (GSM/UMTS) o Tracking Area Code (LTE) (ej: `7308`). Rotulado con `*`. Rango numérico `[-32768 a 32767]`. | ✅ [Dato Entregado]. |
| **Enode B \*** | Input numérico entero | **Sí** | Identificador de estación base eNodeB (ej: `736399`). Rotulado con asterisco `*`. Obligatorio para tecnología LTE. | ✅ [Dato Entregado]. |
| **Controlador** | Lista desplegable (Select) con clear | No (Opcional) | Selector de controlador BSC/RNC (ej: `BSC01HTR`). Posee botón `(X)` de deselección. A pesar del asterisco visual heredado del legacy, a nivel de frontend, API y base de datos es opcional. | ✅ [Confirmado por el Funcional]: No es obligatorio para ninguna tecnología (incluyendo GSM, UMTS, LTE, NR/5G); admite valor nulo o vacío tanto en importador masivo como en edición individual. |
| **ARFCN \*** | Input numérico / texto | **Sí** | Absolute Radio Frequency Channel Number asignado a la portadora. Rotulado con asterisco `*`. Longitud máx. 200 caracteres. | ✅ [Dato Entregado]. Obligatorio en interfaz. |
| **Subtipo (EBC)** | Lista desplegable (Select) | **Sí** | Selector de catálogo de subtipos de estación base: `MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, `PICO-CELDA`, `MICRO-CELDA`, `NANO-CELDA`. | ✅ [Dato Entregado]. 7 valores oficiales en catálogo. |
| **Modelo Equipo** | Lista desplegable (Select) | **Sí** | Selector de modelo de equipamiento / unidad base BBU (ej: `BBU5900`, `DBS3900`). 36 modelos homologados. | ✅ [Dato Entregado]. Catálogo activo (`RN-SIT-163`). |

#### Bloque C: Parámetros de Antena, Radiación e Inclinación RF

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento / Regla Visual As-Is | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Tilt Mecánico** | Input numérico decimal | **Sí** | Inclinación mecánica del soporte de la antena en grados (ej: `0.00`). Admite valores positivos, negativos y decimales. | ✅ [Dato Entregado]. Rango `[-999.99 a 999.99]`. |
| **Tilt Eléctrico** | Input numérico decimal | **Sí** | Inclinación eléctrica del haz de radiación en grados (ej: `6.70`). Numérico decimal. | ✅ [Dato Entregado]. Rango `[-999.99 a 999.99]`. |
| **Azimuth** | Input numérico entero | **Sí** | Orientación geográfica del lóbulo principal en grados respecto al norte geográfico (ej: `220`). Rango estricto `[0 a 360]`. | ✅ [Dato Entregado]. Si excede 360 o es menor a 0, emite error (`RN-SIT-164`). |
| **Altura Antena** | Input numérico decimal | **Sí** | Altura del centro de fase de la antena sobre el nivel del suelo en metros (ej: `45.00`). Valor numérico mayor a cero. | ✅ [Dato Entregado]. |
| **Potencia** | Input numérico decimal | **Sí** | Potencia de transmisión en Watts o dBm (ej: `40.00`). Numérico decimal. Impacta en cálculo de PIRE (`RN-SIT-143`). | ✅ [Dato Entregado]. Rango `[-999.99 a 999.99]`. |
| **Modelo Antena** | Lista desplegable (Select) | **Sí** | Selector conectado al catálogo maestro de antenas homologadas (ej: `ESBANT2R4Y65M`). 133 modelos oficiales. | ✅ [Dato Entregado]. Catálogo activo (`RN-SIT-163`). |

#### Bloque D: Conectividad, Cableado y Fecha de Operación

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento / Regla Visual As-Is | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Pérdida Conector** | Input numérico decimal | **Sí** | Atenuación del conector RF en dB (ej: `0.10`). Numérico decimal. | ✅ [Dato Entregado]. Rango `[-999.99 a 999.99]`. |
| **Modelo Jumper** | Lista desplegable (Select) | **Sí** | Selector de catálogo de jumpers coaxiales homologados (ej: `FSJ4-50B`). 18 modelos en catálogo maestro. | ✅ [Dato Entregado]. Deriva tipo de conector asociado. |
| **Longitud Jumper** | Input numérico entero | **Sí** | Longitud física del cable puente en metros (ej: `3`). Numérico entero positivo mayor o igual a 0. | ✅ [Dato Entregado]. |
| **Fecha Creación** | Datepicker / Input de fecha | **Sí** | Selector de calendario interactivo con formato estricto `DD/MM/YYYY` (ej: `15/09/2026`). No admite fechas futuras inválidas. | ✅ [Dato Entregado]. Formato validado (`RN-SIT-166`). |

#### Bloque E: Controles y Botones de Acción de la Modal

| Botón / Control | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador / As-Is | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Botón `GUARDAR`** | Botón de Acción Primaria (Submit) | **Sí** | Botón con ícono de disquete. Permanece habilitado permitiendo modificar 1, 2, varios o todos los datos. Al hacer clic (evento On-Submit), valida los campos en frontend; si son correctos, despliega el modal de confirmación `MSG-SIT-CNF-011` antes de persistir atómicamente. | ✅ [Confirmado por el Funcional]: El botón no permanece deshabilitado reactivamente; valida al hacer clic (On-Submit) y permite cambiar 1 o más datos. |
| **Botón Cerrar `(X)`** | Botón de Cierre | No | Ubicado en la esquina superior derecha de la modal. Cierra la ventana. El cierre interactivo por clic en backdrop o tecla `Esc` queda habilitado. Si hubo modificaciones sin guardar, solicita confirmación con `MSG-SIT-CNF-001`. | ✅ [Confirmado por el Funcional]: Cierre habilitado mediante botón `(X)`, clic en backdrop y pulsación de tecla `Esc`. |

---

### 3.3 Fuera de Alcance para esta Historia

> 🚫 **Fuera de Alcance Funcional:**
> 1. **Cargas Masivas de Celdas:** El procesamiento en lote mediante archivos CSV cuenta con su propio flujo y wizard transaccional especializado (`HU-SIT-014` a `HU-SIT-032`).
> 2. **Baja y Eliminación de Celdas:** El borrado lógico o físico individual o masivo de celdas no se realiza desde esta modal (`HU-SIT-031`).
> 3. **Modificación de Estructura Geográfica del Sitio:** Los datos de latitud, longitud, altitud y ubigeo territorial no son editables desde este formulario; se heredan estrictamente del Código Único vinculado.
> 4. **Alta Manual de Nuevas Celdas:** La creación desde cero de celdas celulares posee su propio formulario y flujo de aprovisionamiento de infraestructura.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeadas formalmente en el catálogo oficial `01_glosario/reglas_negocio/sites_inventory.md`)*

| Código Oficial | Nombre de la Regla | Condición Funcional | Homologación Input | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Permisos de Acceso y Segregación por Empresa** | El usuario debe poseer un rol activo habilitado. Gestores globales (Integratel/TDP) operan todo el inventario; las empresas colaboradoras (contratistas/torreras) no tienen permisos para editar celdas, Códigos Únicos, usuarios, roles ni ejecutar actualizaciones masivas (su edición se restringe estrictamente a información original cargada por ellos en Búsqueda & Saneamiento). | Regla transversal de seguridad | ✅ Confirmado por el funcional. Restricción absoluta de edición de celdas para contratistas externos. |
| **`RN-SIT-089`** | **Navegación Contextual hacia Edición** | La opción *"Editar celda"* en el menú contextual (`⋮`) captura unívocamente el `Cód. Celda` y abre la modal de edición precargando sus 26 parámetros. | As-Is de navegación en grilla | ✅ Validado. Permite la apertura de la modal. |
| **`RN-SIT-161`** | **Control de Acceso y Autorización para Edición** | El usuario debe contar con el permiso específico `Editar celdas` asignado. Reservado exclusivamente a perfiles internos autorizados (no otorgable a contratistas externos ni torreras). De carecer de él, la acción se bloquea preventivamente y el backend deniega con `HTTP 403` y `MSG-SIT-ERR-114`. | `RN-CEL-001` | ✅ Validado. Control de acceso granular interno. |
| **`RN-SIT-162`** | **Integridad Referencial con Código Único** | Toda celda editada debe estar estrictamente vinculada a un registro válido y activo en el maestro de Códigos Únicos. No se permiten celdas huérfanas o con códigos inexistentes (`MSG-SIT-ERR-117`). | `RN-CEL-002` | ✅ Validado. Integridad referencial mandatoria. |
| **`RN-SIT-163`** | **Validación de Catálogos Activos y Vigentes** | Los valores seleccionados en Banda, Portadora, Modelo Antena, Modelo Equipo, Jumper, Subtipo EBC y Controlador deben corresponder a registros vigentes en los catálogos maestros (`catalogo_campos_cell_inventory.md`). Discrepancias emiten `MSG-SIT-ERR-117`. | `RN-CEL-003` | ✅ Validado contra 8 catálogos oficiales. |
| **`RN-SIT-164`** | **Validación de Tipos de Datos y Rangos Numéricos** | Azimuth debe estar en el rango angular `[0 a 360]` (`MSG-SIT-ERR-118`). Tilts, Potencia, Altura, Pérdida Conector, Longitud Jumper, Sector Físico y ARFCN deben cumplir tipo numérico válido y rangos permitidos (`MSG-SIT-ERR-116`). | `RN-CEL-004` | ✅ Validado. Validación de formato y límites operativos. |
| **`RN-SIT-165`** | **Obligatoriedad Condicionada por Tecnología** | Para LTE es obligatorio eNodeB, Eutran, Cell ID y Lac Tac. Para UMTS, Portadora y Cell ID. Para GSM, Cell ID y Lac Tac. Sector Físico es obligatorio. `Controlador` y `Sector Lógico` son opcionales y admiten valor nulo en todas las tecnologías (`MSG-SIT-ERR-115`). | `RN-CEL-005` | ✅ Confirmado por el funcional: Controlador y Sector Lógico admiten nulo/vacío en todas las tecnologías. |
| **`RN-SIT-166`** | **Formato Temporal y Fecha de Creación** | La fecha de creación debe ingresarse en formato estándar `DD/MM/YYYY`, ser una fecha calendario válida y no ser una fecha futura no permitida por la operativa de red. | `RN-CEL-006` | ✅ Validado. |
| **`RN-SIT-167`** | **Atomicidad y Consistencia Transaccional** | La actualización de los parámetros de la celda debe ejecutarse de forma atómica (principio ACID All-or-Nothing). Si falla alguna validación, se revierte la transacción. Al persistir con éxito, emite `MSG-SIT-SUC-012`. | `RN-CEL-007` | ✅ Validado. Integridad transaccional garantizada. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Mapeados formalmente en `01_glosario/dominios/sites_inventory.md`)*

- **Mensaje de Éxito:**
  - `MSG-SIT-SUC-012` *(Homologa `MSG-SUC-CEL-001`)*: *"La celda se ha actualizado correctamente."*  
    *(✅ Toast superior central con fondo blanco, borde y checkmark verde desplegado tras el guardado exitoso y cierre de la modal - `RN-SIT-167`).*

- **Mensajes de Confirmación:**
  - `MSG-SIT-CNF-001`: *"¿Está seguro de que desea salir? Se perderán los datos no guardados en el formulario."*  
    *(✅ Modal de alerta interactivo al intentar cerrar la modal `(X)` o presionar cancelar cuando existen modificaciones en los campos sin guardar).*
  - `MSG-SIT-CNF-011`: *"¿Está seguro de que desea guardar los cambios de la celda {codigo_celda}?"*  
    *(✅ Confirmado por el funcional: Diálogo modal interactivo previo a persistir los cambios al pulsar "GUARDAR").*

- **Mensajes de Error y Validación de Formulario:**
  - `MSG-SIT-ERR-114` *(Homologa `MSG-ERR-CEL-001`)*: *"No cuenta con los permisos necesarios para modificar esta celda."*  
    *(✅ Control de acceso RBAC denegado al intentar abrir o guardar la edición de celda - `RN-SIT-161`).*
  - `MSG-SIT-ERR-115` *(Homologa `MSG-ERR-CEL-002`)*: *"Los campos marcados con asterisco (*) son obligatorios. Por favor verifique la información."*  
    *(✅ Validación de obligatoriedad transversal en el formulario modal al presionar GUARDAR - `RN-SIT-165`).*
  - `MSG-SIT-ERR-116` *(Homologa `MSG-ERR-CEL-003`)*: *"El valor ingresado en {nombre_campo} debe ser un valor numérico válido."*  
    *(✅ Validación de tipo de dato numérico en parámetros técnicos de radio y dimensiones físicas - `RN-SIT-164`).*
  - `MSG-SIT-ERR-117` *(Homologa `MSG-ERR-CEL-004`)*: *"El código único o catálogo seleccionado no se encuentra activo en el inventario."*  
    *(✅ Validación de integridad referencial contra Código Único y catálogos maestros homologados - `RN-SIT-162`, `RN-SIT-163`).*
  - `MSG-SIT-ERR-118` *(Homologa `MSG-ERR-CEL-005`)*: *"El valor de Azimut debe encontrarse en el rango de 0 a 360 grados."*  
    *(✅ Validación de límite operativo angular en el campo Azimuth - `RN-SIT-164`).*
  - `MSG-SIT-ERR-070`: *"La celda con código {codigo_celda} no existe o no se encuentra disponible."*  
    *(✅ Validación al intentar abrir la modal para una celda eliminada concurrentemente o no encontrada).*

- **Resolución de Puntos y Preguntas Funcionales (✅ 100% Homologado y Cerrado por el Analista):**
  - ✅ **Validación de Botón GUARDAR:** El botón permanece habilitado y valida al hacer clic (evento Submit). Se permite modificar 1, 2, varios o todos los datos.
  - ✅ **Modal de Confirmación previo al Guardado:** Confirmado. Se requiere el modal interactivo con el mensaje `MSG-SIT-CNF-011` (*"¿Está seguro de que desea guardar los cambios de la celda {codigo_celda}?"*) antes de persistir la edición.
  - ✅ **Campo Controlador Opcional:** Confirmado para todas las tecnologías (GSM, UMTS, LTE, NR/5G). A pesar del asterisco visual heredado del legacy, a nivel de frontend, backend y base de datos es opcional y admite valor nulo o vacío (tanto en importador masivo como en edición individual).
  - ✅ **Sector Lógico Opcional:** Confirmado. Admite valor nulo o vacío; no existe relación de dependencia ni restricción entre el número colocado en los sectores y la tecnología.
  - ✅ **Cierre de Modal (Backdrop y Tecla Esc):** Confirmado. El cierre interactivo mediante clic fuera de la modal (backdrop) o pulsando la tecla `Esc` queda habilitado, solicitando confirmación con `MSG-SIT-CNF-001` si existen modificaciones sin guardar.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Opción "Editar celda" en Menú Contextual de Grilla
* **Archivo local:** [`assets/opcion_editar_celda_individualmente_del_listado_celdas.png`](assets/opcion_editar_celda_individualmente_del_listado_celdas.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Grilla principal del módulo Cell Inventory mostrando la tabla de celdas con sus columnas técnicas y el menú contextual de tres puntos verticales (`⋮`) desplegado en la primera columna ("Acción"), destacando la opción *"Editar celda"* con ícono de lápiz.
* **Comportamiento esperado en el nuevo sistema:**  
  Mantener el menú contextual flotante accesible por teclado y clic en Angular 17+, asegurando que la opción solo se habilite si el usuario cuenta con el permiso `Editar celdas` (`RN-SIT-161`).

---

### Referencia Visual 02: Formulario Modal As-Is ("EDITAR CELDA C000193381")
* **Archivo local:** [`assets/modal_editar_celda_individualmente.png`](assets/modal_editar_celda_individualmente.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal con título `EDITAR CELDA C000193381`, distribución de los 26 campos del formulario en filas con controles interactivos (toggle switch de estado de servicio, selectores de catálogos maestros, inputs numéricos y datepicker interactivo), indicadores visuales de obligatoriedad `*` y botón inferior `GUARDAR` con ícono de disquete.
* **Comportamiento esperado en el nuevo sistema:**  
  Modal centrado con backdrop oscuro accesible, agrupamiento de campos mediante fieldsets semánticos (Identificación, Red/RF, Antena e Instalación/Conectividad) y validación reactiva inline en tiempo real.

---

### Referencia Visual 03: Notificación de Guardado Exitoso
* **Archivo local:** [`assets/mensjae_guardado_exitoso_editar_celda_individualmente.png`](assets/mensjae_guardado_exitoso_editar_celda_individualmente.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista de la pantalla tras guardar, donde la ventana modal se cierra automáticamente y se presenta una notificación emergente superior tipo toast con fondo blanco, borde y checkmark verde con el texto: *"La celda se ha actualizado correctamente."* (`MSG-SIT-SUC-012`).
* **Comportamiento esperado en el nuevo sistema:**  
  Toast emergente no bloqueante con autocierre temporal (4 segundos) y actualización automática reactiva de la fila modificada en la grilla sin requerir recarga total de la página.

---

### Referencia Visual 04: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar diseño homologado en Figma cuando el equipo de UI/UX culmine la fase de prototipado interactivo conforme al Design System corporativo.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Legacy):** `/uniquecodes/cell-inventory` -> Menú Cell Inventory.
- **Jira / Ticket Origen:** *(⚠️ Pendiente de registro formal en backlog por el PO)*.
- **Figma / UX:** *(⚠️ Pendiente de homologación por equipo UI/UX)*.
- **Datos de prueba del flujo (✅ Entregado):**
  - Celda ID: `C000193381`
  - Código Único asociado: `PI00399`
  - Nodo: `PI00399_MISKIMAYO`
  - Tecnología / Banda: `GSM` / `850`
  - Cell ID: `14506` | LAC TAC: `7308` | eNodeB: `736399`
  - Antena: `ESBANT2R4Y65M` | Controlador: `BSC01HTR` | Modelo Equipo: `BBU5900`
- **Catálogo Oficial de Campos y Valores:** [`02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md`](../../02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md)
- **Glosario de Términos del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md)
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md)
