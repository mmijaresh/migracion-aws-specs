---
id: HU-SIT-003
title: Creación manual de Código Único de Sitio desde Formulario
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-006
  - RN-SIT-012
  - RN-SIT-013
  - RN-SIT-014
  - RN-SIT-015
  - RN-SIT-016
  - RN-SIT-017
  - RN-SIT-018
  - RN-SIT-020
  - RN-SIT-024
  - RN-SIT-025
  - RN-SIT-026
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `Sites Inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en la sesión técnica de grabación o especificada en los requerimientos.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, supuestos operativos o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-003`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras `HU-SIT-001` y `HU-SIT-002`).*
- **Título de la Historia:** Creación manual de Código Único de Sitio desde Formulario  
  *(✅ Título descriptivo formal validado contra el alcance técnico de la sesión de grabación).*
- **Sistema Origen (Legacy):** Sites Inventory / Hublean (URL: `https://siteinventorydev.plandeobras.com/uniquecodes`).  
  *(✅ Identificado en el flujo operativo y en la traza técnica de navegación).*
- **Módulo Funcional:** Códigos Únicos (`Sites Inventory / Códigos Únicos`).  
  *(✅ Módulo verificado en navegación).*
- **Rol de Usuario (Como):** Usuario autenticado con rol `Operaciones`, `Administrador` o `Implementador` que posea la capacidad oficial `"Crear Codigo Unico"`.  
  *(✅ Perfiles de `permisos_perfiles.md` facultados para la creación de Códigos Únicos en Core Sites).*
- **Acción / Necesidad (Quiero):** Registrar manualmente un nuevo Código Único de Sitio a través de un formulario modal estructurado en tres pestañas (`Resumen`, `Torre` y `Propietario`), completando sus atributos mandatorios.  
  *(✅ Definido a partir del flujo de operación verificado).*
- **Valor / Beneficio (Para):** Incorporar de forma inmediata un nuevo sitio al inventario oficial de infraestructura, asignándole ubicación geográfica validada, características físicas de la torre y condiciones contractuales/propietarias para su posterior uso en despliegues y obras.  
  *(✅ Valor operativo y de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Sites Inventory requiere registrar sitios tanto por flujo automatizado (derivado del proceso de Búsqueda y Saneamiento - B&S) como de manera manual y directa por parte de gestores autorizados para sitios existentes, regularizaciones o nuevas estaciones que no provienen de un flujo previo de B&S. La creación manual permite incorporar estaciones de forma inmediata al inventario con validación de datos maestros.

- **Control de acceso / Precondición de seguridad (✅ Entregado):**  
  El botón "NUEVO" en la barra de acciones superior de la grilla de Códigos Únicos solo se renderiza y activa si el rol del usuario cuenta con el permiso explícito `crear codigo unico` (ver regla `RN-SIT-012`). Si el usuario carece de dicho permiso, el botón no está disponible en la interfaz.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma con credenciales vigentes.
  2. Ingresa al módulo **"Sites Inventory"**.
  3. Selecciona el menú de **"Códigos Únicos"** (por defecto es la pantalla inicial).
  4. Hace clic en el botón primario **"NUEVO"** ubicado en la barra de herramientas superior de la grilla.
  5. El sistema abre la ventana modal interactiva con el formulario de tres pestañas (`Resumen`, `Torre`, `Propietario`), posicionándose inicialmente en la pestaña `Resumen`.

- **Paso posterior en la operación (✅ Entregado):**  
  - Al completar los datos en las tres pestañas y presionar **"GUARDAR"**, el sistema ejecuta la validación transversal de obligatoriedad y formato. Si no hay errores, persiste el registro, cierra la ventana modal y actualiza la grilla principal mostrando el nuevo Código Único en la primera fila (ej: `CIUDAD_BLANCA_1`), disponible para consultas, filtros y operaciones de obras o mantenimiento.
  - ✅ Tras registrar exitosamente los datos en el formulario, el panel de creación se cerrará y el usuario regresará a la vista principal de la grilla. Simultáneamente, el sistema desplegará una notificación visual efímera (Toast) en la parte superior central de la pantalla, mostrando un icono de confirmación verde y el mensaje: "El código unico se ha creado correctamente."

- **Premisa operativa y de validación (✅ Entregado):**  
  Todas las validaciones de obligatoriedad se ejecutan de manera transversal en las tres pestañas al presionar el botón "GUARDAR" (ver regla `RN-SIT-018`). No se permite el guardado si existen campos mandatorios vacíos o con formato inválido en cualquiera de las pestañas; en tal caso, se bloquea la persistencia, se emite el mensaje `MSG-SIT-ERR-005` y se destacan en color rojo los controles infractores en cada pestaña respectiva.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Pantalla de Origen (Grilla Sites Inventory - Barra de Acciones)

| Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Flujo | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Botón "NUEVO"** | Botón de Acción Primario | **Sí** | Se renderiza únicamente si el usuario posee el permiso `crear codigo unico`. Al hacer clic, abre el modal de registro. | ✅ [Dato Entregado] |
| **Grilla de Sitios** | Tabla de datos paginada | No | Al cerrarse el modal con guardado exitoso, la grilla se refresca automáticamente insertando el nuevo registro al inicio. | ✅ [Dato Entregado] |

---

### 3.2 Modal de Creación - Estructura de Pestañas

El formulario modal se organiza en tres pestañas horizontales de navegación secuencial o libre:
1. **Pestaña 1 - Resumen:** Agrupa la situación global del sitio, tráfico móvil, datos de la estación general, estación móvil y ubicación geográfica/territorial. *(Nota: La sección/pestaña `Estación Móvil` es requerida únicamente cuando el `Tipo de estación` es "EBC" o "HBTS"; para las demás tipologías no aplica según la regla `RN-SIT-024`).*
2. **Pestaña 2 - Torre:** Contiene atributos estructurales, alturas vertical/edificación y tipología de mimetizado.
3. **Pestaña 3 - Propietario:** Registra los términos contractuales y la matriz de adquisición/titularidad desglosada en cinco componentes.

---

### 3.3 Matriz de Campos - PESTAÑA 1: RESUMEN

#### A. Sección: Situación Sitio (No se muestra en la creacion, solo en la edicion)

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Estado Global** | Switch Toggle con indicador circular | No | Bloqueado para edición manual en creación (solo editable en modificación posterior). Su valor inicial (`Inactivo`/`Activo`) es derivado automáticamente por el sistema según la regla [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta). | ✅ [Dato Entregado] |
| **Operatividad Global** | Switch Toggle | No | Bloqueado para edición manual en creación (solo editable en modificación posterior). Su valor inicial (`Inoperativo`/`Operativo`) es derivado automáticamente por el sistema según la regla [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta). | ✅ [Dato Entregado] |

#### B. Sección: Tráfico Móvil (No se muestra en la creacion, solo en la edicion)

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Indicador de Tráfico** | Componente visual / Badge | No | Muestra estado visual de presencia de tráfico en el sitio. Informativo. | ✅ [Dato Entregado] |

#### C. Sección: Estación General

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código único similar** | Switch Toggle | No | Estado inicial: `Inactivo`. Permite referenciar si el sitio replica a otro existente. | ✅ [Dato Entregado] |
| **Reubicación** | Switch Toggle | No | Estado inicial: `Inactivo`. Indica si la estación proviene de un proceso de reubicación física. | ✅ [Dato Entregado] |
| **Ran sharing** | Switch Toggle | No | Estado inicial: `Inactivo`. Marca si el sitio comparte equipamiento de radio con otro operador. | ✅ [Dato Entregado] |
| **Nombre de Estación** | Input Texto (Mayúsculas obligatorias) | **Sí** | Permite digitación directa (ej: `CIUDAD_BLANCA_1`). Cuenta con botón interactivo **"GENERAR NOMBRES"** para sugerir nomenclatura estándar corporativa. | ✅ [Dato Entregado] |
| **Tipo de estación** | Dropdown Selector | **Sí** | Catálogo oficial de 9 valores: `EB` / `EBC`, `HBTS`, `CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`. Condiciona la obligatoriedad de la sección/pestaña Estación Móvil (ver [`RN-SIT-024`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-024-requerimiento-condicional-de-estación-móvil-según-tipo-de-estación)). | ✅ [Dato Entregado] |
| **Código del MTC** | Input Texto | No | Identificador alfanumérico regulatorio ante el Ministerio de Transportes y Comunicaciones. | ✅ [Dato Entregado] |
| **Medio Tx** | Dropdown Selector | **Sí** | Catálogo oficial de 4 valores: `FIBRA ÓPTICA`, `SATELITAL`, `MICROONDAS`, `SIN PLAN`. | ✅ [Dato Entregado] |
| **Fecha de Baja de Sitio** | Datepicker (`DD/MM/YYYY`) | No | Fecha estimada o programada de cese operativo. Deshabilitado por defecto en creación; habilitación condicional regulada por la regla [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta). | ✅ [Dato Entregado] |
| **Tipo de Adquisición** | Dropdown Selector | **Sí** | Catálogo de 2 opciones: `Propio`, `OIMR`. | ✅ [Dato Entregado] |
| **Propietario Servicio** | Dropdown Selector | **Sí** | Catálogo oficial de razones sociales corporativas (ej: `INTEGRATEL PERU S.A.A.`, `TDP`, etc.). | ✅ [Dato Entregado] |

#### D. Sección: Estación Móvil

> ⚠️ **Requerimiento Condicional (`RN-SIT-024`):** La pestaña/sección `Estación Móvil` únicamente aplica y es requerida cuando el campo `Tipo de estación` es seleccionado como **`EB`** (o **`EBC`**) o **`HBTS`**. Para cualquier otra tipología (`CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`), esta sección no aplica, se limpia y queda deshabilitada sin exigir datos al guardar.

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Estado de Requerimiento de Alta** | Dropdown Selector | **Condicional** | Habilitado y obligatorio únicamente si `Tipo de estación` es `EB`/`EBC` o `HBTS` ([`RN-SIT-024`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-024-requerimiento-condicional-de-estación-móvil-según-tipo-de-estación)). Para otros tipos no aplica. Catálogo oficial: `Por asignar`, `Asignado`, `En proceso B&S`, `Finalizado B&S`, `En proceso de implementación`, `Inicio de implementación`, `Finalizado implementación`, `Trunco en B&S`, `Trunco en Implementación`. Controla de forma reactiva la habilitación de fechas y derivación de estados según [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta). | ✅ [Dato Entregado] |
| **Última Fecha de Tráfico registrado** | Datepicker (`DD/MM/YYYY`) | No | Fecha del último reporte de tráfico cursado en la estación. Habilitación reactiva regulada por [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta) cuando aplica `RN-SIT-024`. | ✅ [Dato Entregado] |
| **Fecha Inicial de Puesta en Servicio (P.E.S.)** | Datepicker (`DD/MM/YYYY`) | **Condicional** | Fecha formal de inicio de operaciones del sitio. Habilitación y obligatoriedad condicional reguladas por [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta) cuando aplica `RN-SIT-024`. | ✅ [Dato Entregado] |
| **Fecha Trunco** | Datepicker (`DD/MM/YYYY`) | No | Fecha de desistimiento/trunco del requerimiento. Habilitación condicional para estados de trunco regulada por [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta) cuando aplica `RN-SIT-024`. | ✅ [Dato Entregado] |

> ℹ️ **Comportamiento Reactivo y Derivación de Estados:** La lógica de habilitación/bloqueo de controles de fecha, la obligatoriedad condicional de la fecha P.E.S. y la derivación automática de `Estado Global` y `Operatividad Global` se rigen formalmente por la regla canónica [`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta) bajo el alcance condicional de [`RN-SIT-024`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-024-requerimiento-condicional-de-estación-móvil-según-tipo-de-estación) catalogadas en el glosario SSOT.

#### E. Sección: Ubicación

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Dirección (*)** | Input Texto | **Sí** | Dirección física completa del predio o estación. | ✅ [Dato Entregado] |
| **Latitud (*)** | Input Texto Numérico Decimal | **Sí** | Coordenada geográfica decimal con separador punto (ej: `-13.123456`). No admite comas (ver `RN-SIT-013`). | ✅ [Dato Entregado] |
| **Longitud (*)** | Input Texto Numérico Decimal | **Sí** | Coordenada geográfica decimal con separador punto (ej: `-8.12345645`). No admite comas (ver `RN-SIT-013`). | ✅ [Dato Entregado] |
| **Departamento (*)** | Dropdown Selector | **Sí** | Catálogo nacional oficial de 25 departamentos. Dispara cascada a Provincia. | ✅ [Dato Entregado] |
| **Provincia (**)** | Dropdown Selector en cascada | **Sí** | Catálogo dependiente del departamento (196 provincias a nivel nacional). | ✅ [Dato Entregado] |
| **Distrito (**)** | Dropdown Selector en cascada | **Sí** | Catálogo dependiente de la provincia (1,874 distritos a nivel nacional). | ✅ [Dato Entregado] |
| **Centro Poblado (**)** | Dropdown Selector con Búsqueda integrada | **Sí** | Búsqueda y selección dependiente del distrito (maestro relacional externo de alta volumetría), se selecciona automaticamente como sugerencia el centro poblado más cercano segun la latitud y longitud. | ✅ [Dato Entregado] |
| **Código Ubigeo (**)** | Input Texto (Solo lectura) | No | Autocalculado por el sistema con código oficial INEI de 10 dígitos (ej: `2403010001`) al seleccionar Centro Poblado. | ✅ [Dato Entregado] |
| **Tipo de zona (**)** | Input Texto (Solo lectura) | No | Autocalculado según el Ubigeo resuelto (`URBANA` / `RURAL`). Bloqueado para edición manual. | ✅ [Dato Entregado] |
| **M.S.N.M (*)** | Input Numérico Entero | **Sí** | Metros sobre el nivel del mar donde se emplaza el sitio (ej: `10`, `3850`). | ✅ [Dato Entregado] |
| **¿Alrededor centro penitenciario?** | Switch Toggle | No | Flag informativo con tooltip explicativo sobre potencial inhibición/bloqueo legal de señal. | ✅ [Dato Entregado] |

---

### 3.4 Matriz de Campos - PESTAÑA 2: TORRE

#### Sección: Torre

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Ubicación de torre (*)** | Dropdown Selector | **Sí** | Catálogo de 2 opciones: `INDOOR`, `OUTDOOR`. Dispara reactividad sobre clasificación y tipo (ver [`RN-SIT-025`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-025-comportamiento-reactivo-y-habilitación-de-clasificación-y-tipo-de-torre-según-ubicación-indoor--outdoor)):<br>- Si `INDOOR` -> `Clasificación de torre` y `Tipo de torre` no son requeridas y se deshabilitan (se limpian sus valores).<br>- Si `OUTDOOR` -> Se vuelven a habilitar para su selección y adquieren carácter obligatorio. | ✅ [Dato Entregado] |
| **Clasificación de torre (**)** | Dropdown Selector Condicional | Condicional | Catálogo de 3 opciones: `GREENFIELD`, `ROOFTOP`, `MOVIL`. Habilitado y obligatorio únicamente si `Ubicación de torre = OUTDOOR`. Dispara reactividad sobre `Altura de edificio` (ver [`RN-SIT-026`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-026-habilitación-condicional-obligatoriedad-y-formato-de-altura-de-edificio-y-altura-de-torre)):<br>- Si `GREENFIELD` -> `Altura de edificio` no es requerida, por lo que se deshabilita y se limpia el campo.<br>- Si `ROOFTOP` o `MOVIL` -> Se vuelve a habilitar `Altura de edificio` y pasa a ser requerida obligatoriamente. | ✅ [Dato Entregado] |
| **Tipo de torre (**)** | Dropdown Selector Condicional | Condicional | Catálogo oficial de 10 opciones: `Autosoportada`, `Mastil`, `Arriostrada`, `Poste`, `Monopolo`, `Ventada`, `Biposte`, `Fast Site`, `Monoposte`, `Templeteada (riendada)`. Habilitado y obligatorio únicamente si `Ubicación de torre = OUTDOOR`. Si es `INDOOR`, se deshabilita y limpia (ver `RN-SIT-025`). | ✅ [Dato Entregado] |
| **Altura de torre (m) (*)** | Input Numérico Decimal | **Sí** | Altura estructural vertical de la torre expresada en metros. Campo numérico con formato de input decimal (admite punto como separador decimal, ej: `30.00`). | ✅ [Dato Entregado] |
| **Altura de edificio (m) (**)** | Input Numérico Decimal Condicional | Condicional | Altura de la edificación o inmueble base expresada en metros. Campo numérico con formato de input decimal (ej: `12.50`). Condicional según clasificación (ver `RN-SIT-026`):<br>- Si `ROOFTOP` o `MOVIL` -> Habilitado y estrictamente **obligatorio**.<br>- Si `GREENFIELD` (o `Ubicación de torre = INDOOR`) -> No es requerido, se deshabilita y se limpia el campo. | ✅ [Dato Entregado] |
| **Mimetizado tipo (*)** | Dropdown Selector | **Sí** | Catálogo de 5 opciones maestras: `NO REQUIERE`, `2 A 5 METROS`, `5 A 10 METROS`, `MAS DE 10 METROS`, `PROVEEDOR DE INFRAESTRUCTURA PASIVA`. | ✅ [Dato Entregado] |
| **Mimetizado (*)** | Dropdown Selector en cascada | **Sí** | Depende estrictamente de `Mimetizado tipo` (ver `RN-SIT-016`):<br>- Si `NO REQUIERE` -> Fijo en `NO APLICA`.<br>- Si `2 A 5 METROS` -> *Antenas dentro de cercos perimétricos, integradas en fachadas, dentro de paneles de lamas, dentro de estructuras prismáticas*.<br>- Si `5 A 10 METROS` -> *Antenas mimetizadas con radomos, tanque de agua, fachada, mástiles tubulares y antenas trisector*.<br>- Si `MAS DE 10 METROS` -> *Mimetizaciones naturales, uso de postes y antenas trisector*.<br>- Si `PROVEEDOR DE INFRAESTRUCTURA PASIVA` -> *Tipo iglesia, panel publicitario, tanque elevado, monopolos, tri-tower*. | ✅ [Dato Entregado] |

> ℹ️ **Comportamiento Reactivo y Validaciones en Pestaña Torre:**
> 1. **Reactividad por Ubicación de Torre ([`RN-SIT-025`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-025-comportamiento-reactivo-y-habilitación-de-clasificación-y-tipo-de-torre-según-ubicación-indoor--outdoor)):**
>    - Si `Ubicación de torre = INDOOR`: `Clasificación de torre` y `Tipo de torre` no son requeridas, por ende se deshabilitan esas dos opciones y se limpian sus valores.
>    - Si `Ubicación de torre = OUTDOOR`: Se vuelven a habilitar para su selección y adquieren carácter obligatorio.
> 2. **Reactividad por Clasificación de Torre ([`RN-SIT-026`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-026-habilitación-condicional-obligatoriedad-y-formato-de-altura-de-edificio-y-altura-de-torre)):**
>    - Si `Clasificación de torre = GREENFIELD`: La `Altura de edificio (m)` no es requerida, por lo que se deshabilita y se limpia el campo.
>    - Si `Clasificación de torre` es `ROOFTOP` o `MOVIL`: La `Altura de edificio (m)` se vuelve a habilitar y allí sí es estrictamente obligatoria.
> 3. **Formato Numérico Decimal de Alturas:**
>    - Tanto `Altura de torre (m)` como `Altura de edificio (m)` son campos de tipo numérico en metros, con formato de input decimal (utilizando punto `.` como separador decimal, ej: `30.00`, `12.50`), bloqueando caracteres no numéricos o comas.

---

### 3.5 Matriz de Campos - PESTAÑA 3: PROPIETARIO

#### A. Sección: Términos Contractuales

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de instalación** | Checkboxes múltiples | No | Opciones seleccionables:<br>- `[ ] Instalación en Vía Pública`<br>- `[ ] Instalación Equipos por Torrero` | ✅ [Dato Entregado] |
| **Tipo de Gerencia** | Dropdown Selector | No | Catálogo oficial de 2 opciones: `B2B`, `B2C`. | ✅ [Dato Entregado] |

#### B. Sección: Propietario (Matriz por Componente)

##### 1. Componente: Infraestructura
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Indicativo Renta** | Dropdown Selector | **Sí** | Opciones: `Con renta`, `Sin renta`. | ✅ [Dato Entregado] |
| **Tipo de Adquisición** | Dropdown Selector | **Sí** | Opciones: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. | ✅ [Dato Entregado] |
| **Clasificación tercero** | Dropdown Selector Condicional | Condicional | Se habilita y es obligatorio únicamente si `Tipo de Adquisición = Tercero` (ver `RN-SIT-017`). Opciones: `Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad`. En otro caso permanece deshabilitado/oculto. | ✅ [Dato Entregado] |
| **Razón Social de la Empresa** | Dropdown Selector | **Sí** | Catálogo oficial de 30 empresas de telecomunicaciones / torreros homologados. | ✅ [Dato Entregado] |

##### 2. Componente: Piso
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Indicativo Renta** | Dropdown Selector | **Sí** | Opciones: `Con renta`, `Sin renta`. | ✅ [Dato Entregado] |
| **Tipo de Adquisición** | Dropdown Selector | **Sí** | Opciones: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. | ✅ [Dato Entregado] |
| **Clasificación tercero** | Dropdown Selector Condicional | Condicional | Se activa únicamente si `Tipo de Adquisición = Tercero`. Opciones: `Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad`. | ✅ [Dato Entregado] |
| **Razón Social de la Empresa** | Dropdown Selector | **Sí** | Catálogo oficial de empresas y entidades prediales. | ✅ [Dato Entregado] |
| **Subarrendamiento** | Switch Toggle | No | Flag booleano que indica si el piso es objeto de contrato de subarriendo. | ✅ [Dato Entregado] |

##### 3. Componente: Servidumbre de Paso
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Adquisición** | Dropdown Selector | No | Opciones: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. | ✅ [Dato Entregado] |
| **Clasificación tercero** | Dropdown Selector Condicional | Condicional | Se activa únicamente si `Tipo de Adquisición = Tercero`. Opciones idénticas a componentes previos. | ✅ [Dato Entregado] |

##### 4. Componente: Suministro Eléctrico
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Adquisición** | Dropdown Selector | No | Opciones: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. | ✅ [Dato Entregado] |
| **Razón Social de la Empresa** | Dropdown Selector | No | Catálogo de empresas asociadas al suministro. | ✅ [Dato Entregado] |
| **Empresa suministro eléctrico** | Dropdown Selector | No | Catálogo oficial de 25 concesionarias eléctricas: `Consorcio Villacurí`, `Electro Dunas`, `Electro Oriente`, `Electro Pangoa`, `Electro Puno`, `Electro Sur Este`, `Electro Tocache`, `Electro Ucayali`, `Electrocentro`, `ENOSA`, `Hidrandina`, `ENSA`, `Electrosur`, `San Ramón`, `Chacas`, `Paramonga`, `Utcubamba`, `EGEPSA`, `Enel Distribución Perú`, `Chavimochic`, `Luz del Sur`, `Rioja`, `SEAL`, `Adinelsa`. | ✅ [Dato Entregado] |
| **N° de Suministro** | Input Texto | No | Número identificador de cliente / suministro ante la concesionaria. | ✅ [Dato Entregado] |
| **Tarifa** | Dropdown Selector | No | Catálogo de 11 tarifas reguladas: `BT5B`, `BT5`, `BT4`, `MT4`, `MT3`, `BT3`, `MT2`, `BT2`, `CL`, `BT5D`, `BT5A`. | ✅ [Dato Entregado] |
| **Local S.E.** | Input Texto | No | Identificación de la subestación eléctrica de enlace. | ✅ [Dato Entregado] |
| **Potencia Contratada** | Input Texto / Numérico | No | Valor de potencia eléctrica contratada en kW o kVA. | ✅ [Dato Entregado] |

##### 5. Componente: Espacio Adicional
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Indicativo Renta** | Dropdown Selector | No | Opciones: `Con renta`, `Sin renta` (único campo de esta sección). | ✅ [Dato Entregado] |

---

### 3.6 Acciones y Botones del Formulario Modal

| Botón / Acción | Tipo de Control | Comportamiento en Pantalla | Estado / Definición |
| :--- | :--- | :--- | :--- |
| **Botón GUARDAR** | Botón Primario (Submit) | Dispara la validación transversal de las 3 pestañas. Si todo es conforme, envía payload al backend, cierra el modal y emite `MSG-SIT-SUC-001`. Si falla, emite `MSG-SIT-ERR-005` y resalta errores en rojo. | ✅ [Dato Entregado] |
| **Botón CANCELAR** | Botón Secundario | Cierra el modal sin guardar cambios. | ✅ No solicita confirmación antes de descartar datos digitados al cerrar o salir del formulario. |

---

### 3.7 Fuera de Alcance para esta HU

> 🚫 **Exclusiones Explícitas:**  
> - **Disolución contractual:** Descartado formalmente de la implementación actual.
> - **Flujo de Búsqueda y Saneamiento (B&S):** La creación de sitios originados desde expedientes TSS/FVT de saneamiento corresponde a un flujo especializado independiente (otra HU).
> - **Edición posterior de Código Único:** Modificaciones técnicas posteriores, reubicaciones físicas o cambios de tenencia son objeto de sus historias respectivas.
> - **Edición manual de Estado Global y Operatividad en creación:** Los controles `Estado Global` y `Operatividad Global` no admiten manipulación manual directa por el usuario en este formulario modal; sus valores son asignados y calculados automáticamente por el sistema según el `Estado de Requerimiento de Alta` y la fecha de puesta en servicio seleccionada (la alternancia manual se reserva para el flujo de edición posterior).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(La definición canónica de cada regla se gestiona centralizadamente en [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md))*

| Regla Canónica SSOT | Punto de Aplicación / Alcance en esta HU | Estado / Qué falta precisar |
| :--- | :--- | :--- |
| **[`RN-SIT-001`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-001-validación-de-generación-de-código-único)** — Generación de Código Único | Aplica en backend al persistir el sitio para generar la nomenclatura departamental correlativa. | ✅ Validado. Integridad backend. |
| **[`RN-SIT-002`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-002-situacion-de-un-código-único)** — Situación de un Código Único | Define que los atributos de situación (`Estado Global` y `Operatividad Global`) no son editables directamente en el alta. | ✅ Validado. Bloqueado en creación. |
| **[`RN-SIT-006`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-006-identificación-unívoca-de-nombre-de-estación)** — Identificación Unívoca de Nombre | Valida unicidad en backend sobre el campo `Nombre de Estación` al presionar GUARDAR (emite `MSG-SIT-ERR-007`). | ✅ Validado. Unicidad obligatoria. |
| **[`RN-SIT-012`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-012-control-de-acceso-y-permiso-de-creación-de-código-único)** — Control de Acceso y Permiso | Gobierna la visibilidad y activación del botón **"NUEVO"** en la barra de acciones de la grilla principal (`HU-SIT-001`). | ✅ Administrador y Creador C.U son los unicos perfiles con el permiso de "crear codigo unico". |
| **[`RN-SIT-013`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-013-formato-decimal-de-coordenadas-geográficas)** — Formato Decimal de Coordenadas | Valida formato decimal con punto (`.`) sobre `Latitud` y `Longitud` al presionar GUARDAR (emite `MSG-SIT-ERR-006`). | ✅ Validado. Restricción sin comas. |
| **[`RN-SIT-014`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-014-cascada-jerárquica-geográfica)** — Cascada Jerárquica Geográfica | Rige la dependencia secuencial de selectores en Ubicación: Departamento $\rightarrow$ Provincia $\rightarrow$ Distrito $\rightarrow$ Centro Poblado. | ✅ Validado. Cascada sincronizada. |
| **[`RN-SIT-015`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-015-autocálculo-territorial-de-ubigeo-y-tipo-de-zona)** — Autocálculo de Ubigeo y Zona | Resuelve automáticamente en modo solo lectura el código de 10 dígitos y tipo `URBANA`/`RURAL` al elegir Centro Poblado. | ✅ Validado. Integridad territorial. |
| **[`RN-SIT-016`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-016-dependencia-y-bloqueo-de-mimetizado-de-torre)** — Dependencia de Mimetizado | En pestaña Torre, filtra y condiciona las opciones del selector `Mimetizado` según `Mimetizado tipo`. | ✅ Validado. Cascada estructural. |
| **[`RN-SIT-017`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-017-habilitación-condicional-de-clasificación-de-tercero)** — Clasificación de Tercero | En pestaña Propietario, activa el selector `Clasificación tercero` únicamente si `Tipo de Adquisición = Tercero`. | ✅ Validado. Habilitación condicional. |
| **[`RN-SIT-018`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-018-validación-integral-multi-pestaña-transversal-al-guardar)** — Validación Integral Multi-pestaña | Ejecuta validación síncrona transversal de campos mandatorios de las 3 pestañas al presionar GUARDAR (emite `MSG-SIT-ERR-005`). | ✅ Validado. Bloqueo integral. |
| **[`RN-SIT-020`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-020-comportamiento-reactivo-y-derivación-de-estados-por-requerimiento-de-alta)** — Reactividad por Requerimiento de Alta | Rige la reactividad de campos de fecha (`Tráfico`, `P.E.S.`, `Trunco`, `Baja`) y derivación automática de situación según estado de alta. | ✅ [Dato Entregado] Casuísticas en SSOT. |
| **[`RN-SIT-024`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-024-requerimiento-condicional-de-estación-móvil-según-tipo-de-estación)** — Requerimiento Condicional de Estación Móvil | Condiciona la obligatoriedad de la sección/pestaña `Estación Móvil` exclusivamente a tipos `EB`/`EBC` y `HBTS`. Para los demás tipos (`CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`), no aplica estación móvil y se deshabilita/limpia. | ✅ Validado. Regla condicional de formulario y persistencia. |
| **[`RN-SIT-025`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-025-comportamiento-reactivo-y-habilitación-de-clasificación-y-tipo-de-torre-según-ubicación-indoor--outdoor)** — Reactividad de Clasificación y Tipo según Ubicación | En pestaña Torre, al seleccionar `INDOOR` deshabilita y exime de obligatoriedad a `Clasificación de torre` y `Tipo de torre`. Al seleccionar `OUTDOOR`, los habilita y exige como obligatorios. | ✅ [Dato Entregado] Casuística en SSOT. |
| **[`RN-SIT-026`](../../01_glosario/reglas_negocio/sites_inventory.md#rn-sit-026-habilitación-condicional-obligatoriedad-y-formato-de-altura-de-edificio-y-altura-de-torre)** — Obligatoriedad y Formato de Alturas según Clasificación | En pestaña Torre, al seleccionar `GREENFIELD` deshabilita y limpia `Altura de edificio (m)`. Al seleccionar `ROOFTOP` o `MOVIL`, habilita el campo y lo vuelve mandatorio. Aplica formato numérico decimal en metros para alturas. | ✅ [Dato Entregado] Casuística en SSOT. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Los textos canónicos se gestionan centralizadamente en [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md#3-catálogo-oficial-de-mensajes))*

### 5.1 Mensajes de Éxito
- **[`MSG-SIT-SUC-001`](../../01_glosario/dominios/sites_inventory.md#31-mensajes-de-éxito-msg-sit-suc)**:  
  *Contexto de uso:* Notificación Toast verde desplegada tras completarse la persistencia exitosa del sitio y cerrarse el formulario modal.

### 5.2 Mensajes de Error y Bloqueo
- **[`MSG-SIT-ERR-005`](../../01_glosario/dominios/sites_inventory.md#32-mensajes-de-error-y-validación-msg-sit-err)**:  
  *Contexto de uso:* Banner de alerta superior desplegado al presionar GUARDAR si se detectan campos obligatorios vacíos en cualquiera de las 3 pestañas (`RN-SIT-018`).
- **[`MSG-SIT-ERR-006`](../../01_glosario/dominios/sites_inventory.md#32-mensajes-de-error-y-validación-msg-sit-err)**:  
  *Contexto de uso:* Desplegado al detectar separadores de coma (`,`) o caracteres no numéricos en los campos de Latitud o Longitud (`RN-SIT-013`).
- **[`MSG-SIT-ERR-007`](../../01_glosario/dominios/sites_inventory.md#32-mensajes-de-error-y-validación-msg-sit-err)**:  
  *Contexto de uso:* Error devuelto por el backend si se intenta persistir una estación cuyo nombre o código colisiona con un registro existente en la base de datos (`RN-SIT-006`).
- **[`MSG-SIT-ERR-008`](../../01_glosario/dominios/sites_inventory.md#32-mensajes-de-error-y-validación-msg-sit-err)**:  
  *Contexto de uso:* Bloqueo de guardado si se selecciona "Finalizado implementación" sin registrar la Fecha Inicial P.E.S. obligatoria (`RN-SIT-020`).


### 5.3 Mensajes de Confirmación Modal
- **[`MSG-SIT-CNF-001`](../../01_glosario/dominios/sites_inventory.md#33-mensajes-de-confirmación-modal-msg-sit-cnf)**:  
  *Contexto de uso:* Modal de confirmación al presionar "CANCELAR" o la cruz de cierre `✖` habiendo datos digitados en el formulario.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Pestaña 'Resumen' con Datos Generales, Operatividad, Coordenadas y Cascada UBIGEO
* **Archivo local:** [`assets/HU-SIT-003-ref01-formulario-resumen.png`](assets/HU-SIT-003-ref01-formulario-resumen.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en sesión técnica):**  
  Muestra la pestaña inicial `Resumen` del modal de creación, con los bloques de situación inicial (switches inactivos e inoperativos), campos generales de la estación con botón "GENERAR NOMBRES", estado de requerimiento de alta y el formulario de ubicación territorial con coordenadas y autocompletado de UBIGEO.

### Referencia Visual 02: Pestaña 'Torre' con Alturas, Tipos y Mimetizado
* **Archivo local:** [`assets/HU-SIT-003-ref02-formulario-torre.png`](assets/HU-SIT-003-ref02-formulario-torre.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en sesión técnica):**  
  Muestra la pestaña `Torre` con selectores de ubicación (INDOOR/OUTDOOR), clasificación (GREENFIELD/ROOFTOP), catálogo de 10 tipos de soporte estructural, inputs de altura de torre/edificio y la regla de mimetizado condicional.

### Referencia Visual 03: Pestaña 'Propietario' con Matriz de Tenencia y Suministro Eléctrico
* **Archivo local:** [`assets/HU-SIT-003-ref03-formulario-propietario.png`](assets/HU-SIT-003-ref03-formulario-propietario.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en sesión técnica):**  
  Muestra la pestaña `Propietario` con los términos contractuales (checkboxes y gerencia B2B/B2C) y el desglose de titularidad por componentes (Infraestructura, Piso, Servidumbre, Suministro Eléctrico con 25 concesionarias y Espacio Adicional).

### Referencia Documental de Selectores
* **Catálogo Oficial de Selectores:** [`assets/catalogo_selectores_formulario_codigos_unicos.md`](assets/catalogo_selectores_formulario_codigos_unicos.md)  
  *(Fuente consolidada de valores maestros para los 16 dropdowns y catálogos dependientes del formulario).*

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Entorno Desarrollo):** `https://siteinventorydev.plandeobras.com/uniquecodes`  
- **Módulo Legacy:** Sites Inventory / Hublean — Códigos Únicos  
- **Jira / Ticket Origen:** `⚠️ REQ-SIT-003 / JIRA-PENDIENTE` *(Por precisar por el Product Owner)*  
- **Figma / UX To-Be:** `⚠️ Pendiente de entrega por equipo de UX para arquetipo Angular 17+`  
- **Trazabilidad Funcional:** Pertenece al dominio `sites_inventory`, dependiente del listado base `HU-SIT-001` (grilla donde se ubica el botón "NUEVO") y antecedente operativo para la consulta detallada en `HU-SIT-002`.
