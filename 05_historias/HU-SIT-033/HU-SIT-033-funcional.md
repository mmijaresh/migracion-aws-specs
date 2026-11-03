---
id: HU-SIT-033
title: "Especificación Funcional: Edición Individual de Parámetros de Celda en Cell Inventory"
domain: sites_inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-033 -- Especificación Funcional: Edición Individual de Parámetros de Celda en Cell Inventory

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-033
* **Título:** Edición Individual de Parámetros de Celda en Cell Inventory
* **Épica:** Gestión y Consulta Individual de Celdas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación, Roles y Permisos RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos), HU-SIT-013 (Vista de Listado General de Celdas)
* **Prioridad:** Alta
* **Estado:** Generated (Generado - Pendiente de Validación Funcional)
* **Fecha de Emisión:** 2026-11-03

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-11-03 | Antigravity AI / Analista Funcional | Generación limpia inicial de la suite de entregables a partir del borrador auditado y catálogo oficial de reglas de negocio. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En la operativa diaria de las redes móviles celulares a nivel nacional, los ingenieros de radiofrecuencia (RF), optimizadores y planificadores de red requieren reajustar de forma continua los parámetros de configuración de celdas específicas debido a mantenimientos correctivos, optimización de cobertura/capacidad, reemplazo de hardware o reasignación de frecuencias.

En el sistema legacy, los operadores experimentaban los siguientes problemas e ineficiencias:
* **Dependencia Innecesaria de Cargas Masivas:** Para corregir un único parámetro (por ejemplo, reajustar el Azimuth o la Inclinación Eléctrica tras una intervención en torre), los operadores debían armar y subir plantillas CSV completas, con riesgo de alterar celdas no involucradas.
* **Falso Sentido de Habilitación y Mensajes Confusos:** Usuarios con roles de solo lectura o personal de contratistas externos podían acceder a la interfaz de edición y modificar campos, pero al presionar Guardar el sistema emitía el mensaje genérico y frustrante: *"Algo salió mal, por favor intente nuevamente."*, sin clarificar que carecían de permisos.
* **Incertidumbre en la Obligatoriedad de Campos:** Existían campos rotulados visualmente con asterisco obligatorio (como `Controlador`) que en la práctica técnica y operativa son opcionales para diversas tecnologías, generando bloqueos innecesarios o cargas de valores ficticios para burlar el sistema.
* **Pérdida Involuntaria de Datos por Cierres Accidentales:** Si el operador pulsaba la tecla Escape o hacía clic fuera de la modal mientras ingresaba datos técnicos complejos, la ventana se cerraba sin advertencia, perdiéndose el trabajo diligenciado.

### 2.2 Solución Propuesta
Digitalizar y estandarizar la consola interactiva de **Edición Individual de Celdas** integrada en la grilla principal de *Cell Inventory* (`HU-SIT-013`) bajo arquitectura moderna en Angular 17+:
1. **Acceso Contextual Controlado:** Activación desde el menú contextual de fila (`⋮`) con mecanismo preventivo Poka-Yoke: si el usuario no tiene el permiso explícito `Editar celdas`, la opción no se renderiza.
2. **Modal Reactivo y Precargado:** Despliegue de ventana modal emergente con los 26 parámetros técnicos de la celda precargados, distribuidos ergonómicamente en cuatro bloques funcionales (Identificación, Red/Tecnología, Antena/RF e Instalación/Conectividad).
3. **Flexibilidad Operativa Homologada:** Confirmación de que campos como `Controlador` y `Sector Lógico` son opcionales en todas las tecnologías celulares (GSM, UMTS, LTE, NR/5G).
4. **Diálogo de Confirmación Mandatorio:** Incorporación del diálogo interactivo de confirmación (`MSG-SIT-CNF-011`) antes de procesar el guardado atómico.
5. **Control Preventivo de Cierre (Dirty Check):** Si el operador intenta cerrar la modal (vía botón `X`, tecla `Esc` o clic en backdrop) habiendo modificado datos, el sistema solicita confirmación interactiva preventiva (`MSG-SIT-CNF-001`).
6. **Sincronización Reactiva:** Cierre automático y refresco inmediato de la celda en la grilla de origen con notificación Toast de éxito (`MSG-SIT-SUC-012`).

### 2.3 Valor de Negocio y Beneficios
* **Agilidad Operativa:** Ajuste y remediación de parámetros de celdas en tiempo real en menos de 1 minuto sin depender de archivos batch.
* **Integridad de Red y Calidad de Inventario:** Garantía de que los parámetros técnicos cumplen rangos físicos válidos (Azimuth 0°-360°, potencias y pérdidas controladas) y catálogos homologados.
* **Seguridad y Confidencialidad Institucional:** Restricción absoluta para empresas contratistas externas y torreras conforme a `RN-SIT-005`.

---

## 3. Actores y Permisos (RBAC y Segregación de Perfiles)

Conforme a la matriz oficial de perfiles y permisos de Sites Inventory, el acceso a la funcionalidad de edición individual de celdas se rige por la siguiente gobernanza:

| Rol de Usuario | Permisos Requeridos | Ámbito de Acción | Comportamiento en la Interfaz |
| :--- | :--- | :--- | :--- |
| **Ingeniero RF / Planificador / Operador (Integratel / TDP)** | `Editar celdas` y `Visualizar celdas` (`RN-SIT-161`, `RN-SIT-089`) | Nacional (Global) | Visualiza la opción *"Editar celda"* en el menú contextual de fila (`⋮`), accede a la modal, modifica parámetros y confirma el guardado. |
| **Consultor / Auditor / Gestor de Solo Lectura** | `Visualizar celdas` (Sin `Editar celdas`) | Nacional | La opción *"Editar celda"* no se renderiza en la grilla (Poka-Yoke). Solo visualiza *"Ver Log"*. |
| **Empresa Colaboradora (EECC) / Contratista / Torrera Externa** | Roles externos de soporte | Segregada por Empresa | **Prohibición Total:** Ningún usuario externo posee permisos para editar celdas bajo ninguna circunstancia (`RN-SIT-005`). La opción se oculta de UI y todo intento directo se bloquea. |
| **Usuario sin sesión o perfil no asignado** | Ninguno | Sin Acceso | Bloqueo absoluto. Redirección a login o mensaje de acceso no autorizado (`MSG-SIT-ERR-114`). |

---

## 4. Matriz Exhaustiva de Campos y Comportamiento de Pantalla

La ventana modal emergente `EDITAR CELDA {código_celda}` organiza sus 26 controles interactivos en cuatro fieldsets semánticos:

### 4.1 Bloque A: Cabecera, Control Operativo e Identificación del Sitio

| Campo / Control | Tipo de Control | ¿Obligatorio? | Formato / Valores Permitidos | Comportamiento Funcional en Interfaz |
| :--- | :--- | :---: | :--- | :--- |
| **Título Modal** | Encabezado H3 | N/A | Texto: `EDITAR CELDA {código_celda}` (ej: `EDITAR CELDA C000193381`) | Muestra el código inmutable de la celda en edición. Cuenta con botón `(X)` de cierre rápido. |
| **Estado de servicio** | Toggle Switch interactivo | **Sí** | `En Servicio` (Activo / Verde) \| `Fuera de Servicio` (Inactivo / Gris) | Controla el estado operativo del servicio celular de la celda. Precarga el estado actual. Al conmutar, actualiza su etiqueta visual reactiva. |
| **Código único** | Lista desplegable (Select) | **Sí** | Catálogo Maestro de Códigos Únicos (ej: `PI00399`) | Vinculación mandatoria de la celda al sitio físico portante (`RN-SIT-162`). Solo expone sitios activos en el inventario. |
| **Nombre Nodo** | Input de texto libre | No | Alfanumérico (máx. 127 caracteres; ej: `PI00399_MISKIMAYO`) | Identificador descriptivo del nodo técnico de red. Aplica trim automático. |
| **Código Cruce \*** | Input de texto | **Sí** | Alfanumérico (máx. 31 caracteres) | Campo rotulado con asterisco obligatorio `*`. Identificador técnico de cruce. |

### 4.2 Bloque B: Parámetros de Red, Tecnología y Frecuencia

| Campo / Control | Tipo de Control | ¿Obligatorio? | Formato / Valores Permitidos | Comportamiento Funcional en Interfaz |
| :--- | :--- | :---: | :--- | :--- |
| **Sector Físico** | Input numérico entero | **Sí** | Entero positivo $\ge 1$ (ej: `3`) | Posición física de instalación del sector en la torre. No admite decimales ni negativos. |
| **Sector Lógico** | Input numérico entero | No (Opcional) | Entero positivo o nulo (ej: `1`, `7`, vacío) | Identificador lógico de sector en la BBU. **Opcional en todas las tecnologías** (`RN-SIT-165`). No depende de la tecnología seleccionada. |
| **Banda Frecuencia** | Lista desplegable (Select) | **Sí** | Catálogo oficial de 12 bandas: `700`, `850`, `900`, `1900`, `AWS`, `2600`, `3500`, etc. | Selector de banda operativa en MHz. Valida contra catálogo activo (`RN-SIT-163`). |
| **Tecnología** | Lista desplegable (Select) | **Sí** | Catálogo oficial de 6 estándares: `1X`, `GSM`, `UMTS`, `LTE`, `CAMBIUM`, `NR` | Al cambiar de tecnología, el formulario actualiza dinámicamente los requerimientos de obligatoriedad de los campos de red (`RN-SIT-165`). |
| **Número Portadora \*** | Lista desplegable (Select) | **Sí** | Catálogo oficial de 16 portadoras (ej: `L1`, `L2`, `C1`, `C2`, `N1`) | Rotulado con asterisco `*`. Obligatorio para tecnologías multicarrier como UMTS y LTE. |
| **Eutran \*** | Input texto / numérico | Condicional | Alfanumérico (ej: `27439369`) | Rotulado con asterisco `*`. Mandatorio si la tecnología es `LTE` o `NR` (`RN-SIT-165`). |
| **Cell ID \*** | Input numérico entero | **Sí** | Entero positivo (ej: `14506`) | Rotulado con asterisco `*`. Identificador unívoco local a nivel radioeléctrico. Mandatorio en todas las tecnologías activas. |
| **Lac Tac \*** | Input numérico entero | Condicional | Entero en rango `[-32768 a 32767]` (ej: `7308`) | Local Area Code o Tracking Area Code. Mandatorio para tecnologías `GSM`, `UMTS` y `LTE`. |
| **Enode B \*** | Input numérico entero | Condicional | Entero positivo (ej: `736399`) | Identificador de estación base eNodeB. Mandatorio estrictamente si la tecnología es `LTE`. |
| **Controlador** | Select con botón clear `(X)` | No (Opcional) | Catálogo de Controladores vigentes (ej: `BSC01HTR`, `RNC21HTR`, vacío) | Selector de equipo controlador BSC/RNC. **Opcional en todas las tecnologías** (`RN-SIT-165`). Dispone de botón interactivo `(X)` para deseleccionar y dejar el campo en blanco. |
| **ARFCN \*** | Input alfanumérico / numérico | **Sí** | Texto/número (máx. 200 caracteres; ej: `185`) | Absolute Radio Frequency Channel Number asignado. Rotulado con `*`. |
| **Subtipo (EBC)** | Lista desplegable (Select) | **Sí** | 7 valores oficiales: `MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, `PICO-CELDA`, `MICRO-CELDA`, `NANO-CELDA` | Clasificación estructural de la estación base conforme al catálogo de infraestructura. |
| **Modelo Equipo** | Lista desplegable (Select) | **Sí** | Catálogo maestro de 36 modelos de BBU (ej: `BBU5900`, `DBS3900`) | Selector de modelo de unidad base de procesamiento celular (`RN-SIT-163`). |

### 4.3 Bloque C: Parámetros de Antena, Radiación e Inclinación RF

| Campo / Control | Tipo de Control | ¿Obligatorio? | Formato / Valores Permitidos | Comportamiento Funcional en Interfaz |
| :--- | :--- | :---: | :--- | :--- |
| **Tilt Mecánico** | Input numérico decimal | **Sí** | Decimal en rango `[-999.99 a 999.99]` (ej: `0.00`) | Inclinación mecánica del soporte en grados. Admite valores positivos (down-tilt), negativos (up-tilt) y cero. |
| **Tilt Eléctrico** | Input numérico decimal | **Sí** | Decimal en rango `[-999.99 a 999.99]` (ej: `6.70`) | Inclinación eléctrica del haz radioeléctrico en grados. |
| **Azimuth** | Input numérico entero/decimal | **Sí** | Numérico en rango `[0 a 360]` (ej: `220`) | Orientación angular respecto al norte geográfico. Si el valor ingresado es menor a 0 o mayor a 360, resalta error inmediato (`RN-SIT-164`). |
| **Altura Antena** | Input numérico decimal | **Sí** | Decimal estrictamente $> 0.00$ (ej: `45.00`) | Altura física del centro de radiación sobre el terreno en metros. |
| **Potencia** | Input numérico decimal | **Sí** | Decimal en rango `[-999.99 a 999.99]` (ej: `40.00`) | Potencia de transmisión en Watts o dBm. Afecta los cálculos derivados de cobertura y radiación. |
| **Modelo Antena** | Lista desplegable (Select) | **Sí** | Catálogo maestro de 133 modelos (ej: `ESBANT2R4Y65M`) | Selector de modelo de antena homologada (`RN-SIT-163`). |

### 4.4 Bloque D: Conectividad, Cableado y Fecha de Operación

| Campo / Control | Tipo de Control | ¿Obligatorio? | Formato / Valores Permitidos | Comportamiento Funcional en Interfaz |
| :--- | :--- | :---: | :--- | :--- |
| **Pérdida Conector** | Input numérico decimal | **Sí** | Decimal en rango `[-999.99 a 999.99]` dB (ej: `0.10`) | Pérdida de inserción por conectores y adaptadores RF. |
| **Modelo Jumper** | Lista desplegable (Select) | **Sí** | Catálogo maestro de 18 modelos (ej: `FSJ4-50B`) | Selector de modelo de cable puente coaxial flexible. |
| **Longitud Jumper** | Input numérico entero | **Sí** | Entero positivo $\ge 0$ metros (ej: `3`) | Longitud física del jumper. |
| **Fecha Creación** | Datepicker interactivo | **Sí** | Fecha en formato `DD/MM/YYYY` (ej: `15/09/2026`) | Selector calendario con validación de sintaxis estricta. Bloquea fechas futuras que superen el día actual (`RN-SIT-166`). |

### 4.5 Bloque E: Controles y Botones de Acción de la Modal

| Botón / Control | Tipo de Control | ¿Obligatorio? | Acción y Comportamiento Funcional | Mensaje / Diálogo Asociado |
| :--- | :--- | :---: | :--- | :--- |
| **Botón `GUARDAR`** | Botón primario (Submit con ícono de disquete) | **Sí** | Permanece habilitado permitiendo alterar 1, varios o todos los datos. Al hacer clic (evento On-Submit), dispara la validación general de frontend; si todos los campos son válidos, despliega el diálogo modal interactivo `MSG-SIT-CNF-011`. Si el usuario confirma, despacha la actualización atómica (`RN-SIT-167`). | Diálogo: `MSG-SIT-CNF-011`<br>Éxito: `MSG-SIT-SUC-012` |
| **Botón Cerrar `(X)`** | Botón de cierre en cabecera | No | Cierra la modal. El cierre interactivo mediante pulsación de tecla `Esc` o clic en el área exterior oscurecida (backdrop) está habilitado. Si el formulario fue modificado (estado *dirty*), intercepta con diálogo preventivo `MSG-SIT-CNF-001`. Si no hubo cambios, cierra directamente. | Diálogo preventivo: `MSG-SIT-CNF-001` |

---

## 5. Reglas de Negocio y Validaciones Aplicables

```mermaid
flowchart TD
    subgraph SG_VALIDACIONES ["Validaciones On-Submit al presionar GUARDAR"]
        V1{"¿Usuario autorizado?<br>(RN-SIT-161 / RN-SIT-005)"}
        V2{"¿Campos obligatorios<br>completos? (RN-SIT-165)"}
        V3{"¿Azimuth en rango<br>[0 a 360]? (RN-SIT-164)"}
        V4{"¿Rangos numéricos<br>válidos? (RN-SIT-164)"}
        V5{"¿Código Único y catálogos<br>activos? (RN-SIT-162 / 163)"}
        V6{"¿Fecha creación válida<br>no futura? (RN-SIT-166)"}
        CNF["💬 Desplegar Diálogo Modal MSG-SIT-CNF-011"]
        PERSIST["💾 Persistir Celda Atómicamente (RN-SIT-167)"]
        ERR_PERM["🚫 Error MSG-SIT-ERR-114"]
        ERR_OBLIG["⚠️ Error MSG-SIT-ERR-115"]
        ERR_AZI["⚠️ Error MSG-SIT-ERR-118"]
        ERR_NUM["⚠️ Error MSG-SIT-ERR-116"]
        ERR_CAT["⚠️ Error MSG-SIT-ERR-117"]
    end

    V1 -->|"No"| ERR_PERM
    V1 -->|"Sí"| V2
    V2 -->|"Incompleto"| ERR_OBLIG
    V2 -->|"Completo"| V3
    V3 -->|"Fuera de rango"| ERR_AZI
    V3 -->|"Válido"| V4
    V4 -->|"Inválido"| ERR_NUM
    V4 -->|"Válido"| V5
    V5 -->|"Inactivo o Inválido"| ERR_CAT
    V5 -->|"Válido"| V6
    V6 -->|"Válido"| CNF
    CNF -->|"Usuario Confirma"| PERSIST
```

* **`RN-SIT-005`: Permisos de Acceso y Segregación por Empresa:**  
  Los gestores de Integratel / Telefónica pueden editar cualquier celda a nivel nacional. Los usuarios pertenecientes a Empresas Colaboradoras (EECC) o contratistas externos tienen denegado de forma absoluta el acceso a la edición de celdas (tanto individual como masivamente), sin excepción de titularidad de sitio.
* **`RN-SIT-089`: Navegación Contextual y Mecanismo Poka-Yoke de UI:**  
  La opción *"Editar celda"* en el menú contextual de fila (`⋮`) solo se despliega si el usuario posee el permiso `Editar celdas`. Si no cuenta con este permiso, la opción se oculta de la grilla para evitar errores frustrantes.
* **`RN-SIT-161`: Control de Acceso y Autorización para Edición:**  
  Toda solicitud de edición requiere el permiso formal `Editar celdas`. De no poseerlo, el sistema bloquea la acción emitiendo el mensaje `MSG-SIT-ERR-114`.
* **`RN-SIT-162`: Integridad Referencial con Código Único:**  
  La celda debe permanecer vinculada a un Código Único válido y activo en el catálogo maestro de sitios físicos. Si el código ingresado no existe o fue dado de baja, se emite `MSG-SIT-ERR-117`.
* **`RN-SIT-163`: Validación de Catálogos Activos y Vigentes:**  
  Todos los valores seleccionables en listas desplegables deben corresponder a registros activos en los 8 catálogos oficiales de Cell Inventory. De no coincidir, se emite `MSG-SIT-ERR-117`.
* **`RN-SIT-164`: Validación de Tipos de Datos y Rangos Numéricos:**  
  - `Azimuth`: Rango estricto `[0 a 360]` grados (`MSG-SIT-ERR-118`).
  - `Tilts`, `Potencia`, `Pérdida Conector`: Rango `[-999.99 a 999.99]` (`MSG-SIT-ERR-116`).
  - `Altura Antena`: Valor estrictamente mayor a `0` metros (`MSG-SIT-ERR-116`).
  - `Longitud Jumper`: Entero mayor o igual a `0` metros.
  - `Sector Físico`: Entero positivo mayor a `0`.
* **`RN-SIT-165`: Obligatoriedad Condicionada por Tecnología:**  
  - Tecnología `LTE`: Obligatorio `Enode B`, `Eutran`, `Cell ID` y `Lac Tac`.
  - Tecnología `UMTS`: Obligatorio `Número Portadora` y `Cell ID`.
  - Tecnología `GSM`: Obligatorio `Cell ID` y `Lac Tac`.
  - Tecnología `NR`: Obligatorio `Cell ID` y `Eutran`.
  - `Sector Físico`: Obligatorio en todas las tecnologías.
  - **Flexibilidad Homologada:** `Controlador` y `Sector Lógico` son opcionales en todas las tecnologías (admiten valor nulo o vacío).
* **`RN-SIT-166`: Formato Temporal y Fecha de Creación:**  
  El campo Fecha Creación debe ingresarse en formato `DD/MM/YYYY`, ser una fecha calendario válida y no ser una fecha futura no permitida.
* **`RN-SIT-167`: Atomicidad y Consistencia Transaccional:**  
  - **Confirmación Obligatoria:** Al presionar `GUARDAR` con datos válidos, se despliega el diálogo interactivo `MSG-SIT-CNF-011` antes de persistir.
  - **Atomicidad Transaccional:** La persistencia se ejecuta como un bloque atómico. Ante éxito, emite la notificación Toast `MSG-SIT-SUC-012`, cierra la modal y refresca la fila en la grilla sin recargar la página.
  - **Control de Descarte (Dirty Check):** Si el usuario intenta salir (`X`, `Esc` o backdrop) con datos modificados, se despliega el diálogo preventivo `MSG-SIT-CNF-001`.

---

## 6. Mensajería Oficial del Sistema

| Código Oficial | Categoría | Texto Oficial del Mensaje | Comportamiento y Renderizado UI |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-SUC-012`** | Éxito | `"La celda se ha actualizado correctamente."` | Toast flotante superior central, fondo blanco con bordes y checkmark verde, autocierre a los 4 segundos. |
| **`MSG-SIT-CNF-011`** | Confirmación | `"¿Está seguro de que desea guardar los cambios de la celda {codigo_celda}?"` | Diálogo modal interactivo centrado con botones `Aceptar` y `Cancelar`, previo a la persistencia definitiva. |
| **`MSG-SIT-CNF-001`** | Confirmación | `"¿Está seguro de que desea salir? Se perderán los datos no guardados en el formulario."` | Diálogo modal preventivo al intentar cerrar la modal con cambios sin guardar (estado *dirty*). |
| **`MSG-SIT-ERR-114`** | Error RBAC | `"No cuenta con los permisos necesarios para modificar esta celda."` | Alerta de bloqueo y denegación de acceso ante falta del permiso `Editar celdas`. |
| **`MSG-SIT-ERR-115`** | Validación | `"Los campos marcados con asterisco (*) son obligatorios. Por favor verifique la información."` | Mensaje de validación en formulario modal resaltando los campos requeridos vacíos. |
| **`MSG-SIT-ERR-116`** | Validación | `"El valor ingresado en {nombre_campo} debe ser un valor numérico válido."` | Microtexto de error debajo del campo numérico con formato o caracteres inválidos. |
| **`MSG-SIT-ERR-117`** | Validación | `"El código único o catálogo seleccionado no se encuentra activo en el inventario."` | Alerta cuando el Código Único o catálogo seleccionado no existe o está inactivo. |
| **`MSG-SIT-ERR-118`** | Validación | `"El valor de Azimut debe encontrarse en el rango de 0 a 360 grados."` | Microtexto de validación angular bajo el campo Azimuth cuando el valor es $<0$ o $>360$. |
| **`MSG-SIT-ERR-070`** | Error Not Found | `"La celda con código {codigo_celda} no existe o no se encuentra disponible."` | Alerta si la celda fue eliminada concurrentemente o no se encuentra en el inventario. |

---

## 7. Flujo Operativo y Proceso de Negocio

El siguiente diagrama detalla la interacción paso a paso entre el Usuario Operativo y la Interfaz de Usuario:

```mermaid
sequenceDiagram
    autonumber
    actor U as "Usuario (Ingeniero RF / Editor)"
    participant G as "Grilla Cell Inventory (HU-SIT-013)"
    participant M as "Modal Editar Celda (HU-SIT-033)"
    participant D as "Diálogo Confirmación"
    participant S as "Servicio de Inventario"

    U->>G: Ubica la celda requerida y hace clic en Acción (⋮)
    Note over G: Evalúa permiso Editar celdas (Poka-Yoke)
    G-->>U: Despliega menú contextual con opción 'Editar celda'
    U->>G: Clic en opción 'Editar celda'
    G->>S: Solicita parámetros actuales de la celda
    S-->>M: Retorna valores vigentes
    M-->>U: Despliega ventana modal con 26 campos precargados
    
    rect rgb(240, 248, 255)
        Note over U,M: Fase de Modificación de Datos
        U->>M: Modifica uno o varios parámetros (Azimuth, Potencia, etc.)
        alt Desea cancelar operación con cambios (X, Esc o Backdrop)
            U->>M: Intenta cerrar la ventana
            M->>D: Detecta estado sucio -> Despliega MSG-SIT-CNF-001
            alt Confirma cancelar
                U->>D: Clic en 'Aceptar'
                D-->>M: Cierra diálogo y descarta cambios
                M-->>G: Cierra modal retornando a la grilla
            else Cancela salida
                U->>D: Clic en 'Cancelar'
                D-->>M: Cierra diálogo y mantiene modal abierta con datos editados
            end
        end
    end

    U->>M: Hace clic en botón 'GUARDAR'
    Note over M: Ejecuta validaciones locales de campos y tecnología
    alt Existen errores de validación (Azimuth, campos requeridos)
        M-->>U: Resalta campos en rojo y despliega MSG-SIT-ERR-115 / MSG-SIT-ERR-118
    else Datos válidos en pantalla
        M->>D: Despliega diálogo de confirmación MSG-SIT-CNF-011
        U->>D: Hace clic en botón 'Aceptar'
        D->>S: Despacha solicitud atómica de guardado
        S-->>M: Confirma persistencia exitosa (HTTP 200)
        M-->>U: Despliega Toast superior MSG-SIT-SUC-012 ('La celda se ha actualizado correctamente.')
        M-->>G: Cierra automáticamente la modal
        G-->>U: Refresca reactivamente la fila en la grilla con nuevos valores
    end
```

---

## 8. Escenarios de Comportamiento BDD (Gherkin)

```gherkin
@HU-SIT-033 @smoke @happy_path
Scenario: Modificación exitosa de parámetros operativos y radioeléctricos
  Given un usuario autenticado con perfil interno y permiso "Editar celdas" se encuentra en la grilla de Cell Inventory
  When hace clic en el botón de opciones contextuales (⋮) de la celda "C000193381"
  And selecciona la opción "Editar celda"
  Then el sistema despliega la ventana modal "EDITAR CELDA C000193381" con los 26 campos técnicos precargados
  When el usuario modifica el campo "Azimuth" al valor "225"
  And ajusta el campo "Potencia" al valor "45.00"
  And conmute el switch "Estado de servicio" a "En Servicio"
  And hace clic en el botón "GUARDAR"
  Then el sistema valida que los campos cumplen los formatos requeridos
  And despliega el diálogo modal de confirmación con el mensaje "MSG-SIT-CNF-011" ("¿Está seguro de que desea guardar los cambios de la celda C000193381?")
  When el usuario pulsa el botón "Aceptar"
  Then el sistema persiste los cambios de forma atómica
  And despliega el toast superior con el mensaje "MSG-SIT-SUC-012" ("La celda se ha actualizado correctamente.")
  And la ventana modal se cierra automáticamente
  And la grilla principal actualiza la fila correspondiente reflejando los nuevos valores sin recargar la página

@HU-SIT-033 @security @restriccion_eecc
Scenario: Bloqueo de acceso y ocultamiento de opción para contratistas externos (EECC)
  Given un usuario autenticado pertenece a una Empresa Colaboradora externa
  When accede a la vista de Cell Inventory y abre el menú de opciones (⋮) de una celda
  Then el menú contextual únicamente muestra la opción "Ver Log"
  And la opción "Editar celda" permanece oculta de la interfaz (Poka-Yoke de UI)
  And si el usuario intenta invocar directamente el servicio de edición se le deniega el acceso con el mensaje "MSG-SIT-ERR-114"

@HU-SIT-033 @validation @azimuth_invalido
Scenario: Bloqueo de guardado ante valor de Azimuth fuera del rango 0 a 360
  Given el usuario se encuentra en la modal de edición de la celda "C000193381"
  When ingresa el valor "361" en el campo "Azimuth"
  And presiona el botón "GUARDAR"
  Then el sistema cancela el guardado preventivamente
  And resalta el campo "Azimuth" en estado de error visual
  And despliega el microtexto de validación "MSG-SIT-ERR-118" ("El valor de Azimut debe encontrarse en el rango de 0 a 360 grados.")
  And el diálogo de confirmación "MSG-SIT-CNF-011" no se despliega

@HU-SIT-033 @validation @flexibilidad_campos_opcionales
Scenario: Guardado satisfactorio dejando vacíos los campos opcionales Controlador y Sector Lógico
  Given el usuario tiene abierta la modal de edición para una celda con tecnología "LTE"
  When hace clic en el botón de borrado (X) del selector "Controlador" dejándolo en blanco
  And borra todo el contenido del campo "Sector Lógico" dejándolo vacío
  And presiona el botón "GUARDAR"
  Then el sistema reconoce ambos campos como opcionales según la regla RN-SIT-165
  And despliega el diálogo de confirmación "MSG-SIT-CNF-011"
  When el usuario confirma la operación
  Then el sistema guarda exitosamente la celda admitiendo los valores nulos en dichos campos

@HU-SIT-033 @ux @confirmacion_descarte_cambios
Scenario: Advertencia de descarte de cambios al intentar cerrar la modal modificada
  Given el usuario ha modificado el campo "Tilt Eléctrico" a "8.50" en la modal de edición
  When presiona la tecla "Escape" o hace clic sobre el área oscurecida exterior (backdrop)
  Then el sistema detecta que el formulario se encuentra en estado modificado (dirty)
  And despliega el diálogo modal interactivo con el mensaje "MSG-SIT-CNF-001" ("¿Está seguro de que desea salir? Se perderán los datos no guardados en el formulario.")
  When el usuario hace clic en "Cancelar"
  Then el diálogo se cierra y la modal de edición permanece abierta preservando el valor "8.50" modificado
```

---

## 9. Evidencias Visuales y Referencias As-Is

### Referencia Visual 01: Disparador en Menú Contextual de Grilla
* **Archivo local:** [`assets/opcion_editar_celda_individualmente_del_listado_celdas.png`](assets/opcion_editar_celda_individualmente_del_listado_celdas.png)
* **Descripción:** Vista general de la grilla principal de Cell Inventory con el menú contextual de tres puntos (`⋮`) desplegado en la columna Acción, destacando la opción *"Editar celda"* acompañada de ícono de lápiz.

### Referencia Visual 02: Formulario Modal de Edición
* **Archivo local:** [`assets/modal_editar_celda_individualmente.png`](assets/modal_editar_celda_individualmente.png)
* **Descripción:** Ventana modal titulada `EDITAR CELDA C000193381` que expone los 26 controles distribuidos en cuatro fieldsets semánticos (Identificación, Red, Antena, Instalación) y el botón inferior `GUARDAR` con ícono de disquete.

### Referencia Visual 03: Notificación de Guardado Satisfactorio
* **Archivo local:** [`assets/mensjae_guardado_exitoso_editar_celda_individualmente.png`](assets/mensjae_guardado_exitoso_editar_celda_individualmente.png)
* **Descripción:** Pantalla posterior al guardado exitoso mostrando el cierre de la modal y el despliegue del toast superior verde con el mensaje `MSG-SIT-SUC-012`: *"La celda se ha actualizado correctamente."*.

---

## 10. Trazabilidad y Quality Gates Funcionales

### 10.1 Criterios de Aceptación Funcional (DoR / DoD)
* **Completitud Funcional:** Todos los 26 campos del formulario han sido validados exhaustivamente conforme a los catálogos oficiales de Cell Inventory.
* **Alineación con Glosario:** Cero discrepancias terminológicas frente a `01_glosario/dominios/sites_inventory.md` y `01_glosario/reglas_negocio/sites_inventory.md`.
* **Aislamiento de Frontera:** La especificación funcional define estrictamente la lógica de negocio y comportamiento de interfaz de usuario sin entidades técnicas.
* **Accesibilidad y Usabilidad:** Navegación por teclado completa (Tab, Esc, Enter), estados de foco visibles y retroalimentación reactiva inmediata.
