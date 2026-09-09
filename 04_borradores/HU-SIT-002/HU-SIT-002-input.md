---
id: HU-SIT-002
title: Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)
epic: Sites Inventory
domain: sites_inventory
bounded_context: sites_inventory
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-009
  - RN-SIT-010
  - RN-SIT-011
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `Sites Inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-08  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador o verificada en la evidencia técnica de grabación.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-002`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras `HU-SIT-001`).*
- **Título de la Historia:** Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)  
  *(✅ Título descriptivo formal validado contra el alcance técnico de la sesión de grabación).*
- **Sistema Origen (Legacy):** Sites Inventory / GESOSIS (`plandeobras.com`).  
  *(✅ Identificado en el flujo operativo y en la URL de prueba).*
- **Módulo Funcional:** Unique Codes / Códigos Únicos (`/uniquecodes/#!` y `/uniquecodes/{codigo_unico}`).  
  *(✅ Módulo verificado en navegación).*
- **Rol de Usuario (Como):** Gestor de Implementación / Gestor de Operaciones.  
  *(⚠️ El analista funcional debe confirmar si otros perfiles como Gestor de Energía, Gestor Legal, Gestor de Contratos o Contratistas externos tienen habilitado el acceso a esta ficha según la matriz de permisos de `RN-SIT-005`).*
- **Acción / Necesidad (Quiero):** Acceder a la información detallada de un sitio específico a partir de la grilla de Códigos Únicos mediante la opción "Ver Detalle", navegando de forma reactiva entre sus pestañas de Información Básica, Torre, Propietario / Infraestructura y Actividades.  
  *(✅ Definido a partir del flujo de operación verificado).*
- **Valor / Beneficio (Para):** Consultar, auditar y validar los atributos técnicos maestros, datos del soporte estructural e historial de intervenciones del sitio (ej: código `AR00863`) en modo solo lectura, garantizando la integridad de los datos sin riesgo de alteración accidental antes de emitir órdenes de trabajo o aprobaciones de mantenimiento.  
  *(✅ Valor operativo y de control de riesgo confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En las operaciones de telecomunicaciones y despliegue de infraestructura, los gestores de operaciones e implementación requieren auditar frecuentemente la información técnica consolidada de un sitio registrado para verificar su condición operativa, titularidad, tipo de torre y trabajos ejecutados antes de emitir órdenes de trabajo, autorizar mantenimientos o gestionar regularizaciones prediales. La consulta centralizada evita dispersión de datos y previene errores en obra.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario autenticado accede al módulo de Códigos Únicos (`https://siteinventory.plandeobras.com/uniquecodes/#!`).
  2. Visualiza la grilla general de sitios (con paginación y filtros operativos).
  3. Identifica el registro objetivo (en la evidencia de sesión: fila 8 correspondiente al sitio `AR00863`).
  4. Despliega el menú contextual de acciones por fila (icono kebab / tres puntos verticales `⋮`).
  5. Selecciona la opción **"Ver Detalle"**, la cual ejecuta la redirección hacia la ficha técnica en la ruta `/uniquecodes/{codigo_unico}` (ej: `/uniquecodes/AR00863`).

- **Paso posterior en la operación (⚠️ FALTA AGREGAR / POR DEFINIR):**  
  - Tras auditar los bloques de información básica, características de la torre, datos de infraestructura/propietario y bitácora de actividades, el operador puede retornar a la grilla general mediante la barra de navegación/breadcrumb, o bien continuar hacia otros módulos de Sites Inventory (ej: Búsqueda y Saneamiento, Mantenimiento, Cell Inventory, Descomisión / Baja de Sitios o vinculación a una obra en Gestión de Obras).  
  - ⚠️ *El funcional debe definir si la ficha contará con accesos directos ("deep linking") para iniciar trámites derivados sobre el sitio consultado (ej: botón "Solicitar Mantenimiento" o "Iniciar Baja") o si se mantendrá como visor puro de consulta.*

- **Premisa de Estado Operativo y Modo de Visualización (✅ Entregado):**  
  - El sitio debe encontrarse previamente registrado en el inventario con un Código Único válido (ej: `AR00863`).
  - La visualización de la ficha técnica en esta historia es estrictamente de **solo lectura (consulta)** para este perfil, no admitiendo edición de campos ni reasignación de códigos dentro de esta pantalla.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Pantalla de Origen (Grilla Sites Inventory - `/uniquecodes/#!`)

| Control en Grilla | Tipo de Control | Comportamiento en el Flujo | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Grilla de Sitios** | Tabla de datos paginada | Muestra el listado de sitios registrados con paginación de 10 registros por vista. | ✅ Dato entregado. |
| **Columna Acción** | Menú desplegable contextual (Kebab `⋮`) | Al hacer clic en el botón de la fila, despliega el listado de acciones permitidas para el sitio seleccionado. | ✅ Verificado en captura (fila 8). |
| **Opción "Ver Detalle"** | Enlace / Botón de menú | Redirige al usuario a la URL de detalle `/uniquecodes/{codigo_unico}` cargando los datos del sitio. | ✅ Dato entregado. |

---

### 3.2 Pantalla de Detalle de Sitio (`/uniquecodes/{codigo_unico}`)

#### Estructura de Navegación Secundaria (Pestañas / Tabs)

La vista de detalle organiza la información en cuatro pestañas horizontales de navegación reactiva:
1. **Tab 1 - Información Básica:** Activa por defecto al ingresar. Agrupa los datos generales, ubicación y estados del sitio organizados en agrupadores (fieldsets).
2. **Tab 2 - Torre:** Datos estructurales del soporte de antenas.
3. **Tab 3 - Propietario:** Atributos de infraestructura, titularidad de servicios y condiciones de predio.
4. **Tab 4 - Actividades:** Bitácora cronológica de eventos, solicitudes de saneamiento y órdenes de trabajo asociadas.

---

### 3.3 Matriz de Controles e Información Inspeccionada en la Ficha

#### A. Pestaña 'Información Básica' (Fieldsets de Datos Maestros)

| Campo / Control | Tipo de Control | Modo | Valor de Referencia (AR00863) | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Único** | Texto / Badge identificador | Solo lectura | `AR00863` | ✅ Confirmado en grabación. |
| **Nombre Estación** | Campo de texto | Solo lectura | `OCONA_REEM` | ✅ Confirmado en grabación. |
| **Estado Global** | Badge semántico | Solo lectura | `ACTIVO` | ✅ Confirmado en grabación. |
| **Operatividad Global** | Badge semántico | Solo lectura | `OPERATIVO` | ✅ Confirmado en grabación. |
| **Tipo de Estación** | Campo de texto | Solo lectura | `EBC` | ✅ Confirmado en grabación. |
| **Estado Req. Alta** | Badge semántico | Solo lectura | `finalizado-implementacion` | ⚠️ *Definir catálogo exhaustivo de estados del requerimiento de alta.* |
| **Departamento** | Campo de texto | Solo lectura | `AREQUIPA` | ✅ Confirmado en grabación. |
| **Provincia** | Campo de texto | Solo lectura | `CAMANA` | ✅ Confirmado en grabación. |
| **Distrito** | Campo de texto | Solo lectura | `OCONA` | ✅ Confirmado en grabación. |
| **Dirección / Predio** | Campo de texto | Solo lectura | `CALLE PRINCIPAL S/N - PREDIO EL CARMEN` | ✅ Confirmado en grabación. |
| **Latitud** | Campo numérico decimal | Solo lectura | `-16.425120` | ✅ Confirmado en grabación. |
| **Longitud** | Campo numérico decimal | Solo lectura | `-73.104580` | ✅ Confirmado en grabación. |
| **Fecha P.E.S.** | Campo de fecha | Solo lectura | `15/04/2021` (o nulo) | ✅ Confirmado en grabación. |
| **Fecha Tráfico** | Campo de fecha | Solo lectura | `20/04/2021` (o nulo) | ✅ Confirmado en grabación. |
| **Renta** | Campo de texto | Solo lectura | `Predio Arrendado` | ⚠️ *Precisar si este campo se visualiza en este fieldset o en Tab Propietario.* |
| **Disolución Contractual** | Campo de texto | Solo lectura | `No Aplica` (o motivo si disuelto) | ⚠️ *Confirmar visibilidad condicional según estado del contrato.* |

---

#### B. Pestaña 'Torre' (Soporte Estructural)

| Campo / Atributo | Tipo de Control | Modo | Valor de Referencia | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Torre** | Campo de texto | Solo lectura | `Autosoportada` (Monopolo, Mástil, etc.) | ✅ Confirmado en sesión técnica. |
| **Altura de la Torre** | Numérico con unidad | Solo lectura | `30.00 m` | ✅ Confirmado en sesión técnica. |
| **Titularidad / Propiedad** | Campo de texto | Solo lectura | `Propiedad Integratel` (o tercero) | ✅ Confirmado en sesión técnica. |
| **Instalador de la Torre** | Campo de texto | Solo lectura | `CONTRATA_TORRES_SUR_SAC` | ✅ Confirmado en sesión técnica. |
| **Torrero Responsable** | Campo de texto | Solo lectura | `TORRERO_OFICIAL_01` | ✅ Confirmado en sesión técnica. |
| **Fecha Instalación Torre** | Campo de fecha | Solo lectura | `10/02/2021` | ⚠️ *Definir si es un campo obligatorio en el modelo histórico legacy.* |

---

#### C. Pestaña 'Propietario' / Infraestructura

| Campo / Atributo | Tipo de Control | Modo | Valor de Referencia | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Propietario del Servicio** | Campo de texto | Solo lectura | `TDP` | ✅ Confirmado en sesión técnica. |
| **Propietario Infraestructura**| Campo de texto | Solo lectura | `INTEGRATEL` | ✅ Confirmado en sesión técnica. |
| **Instalación Pública** | Indicador Booleano | Solo lectura | `No` (Predio Privado) | ✅ Confirmado en sesión técnica. |
| **Equipamiento Complementario**| Bloque de atributos | Solo lectura | Por especificar | ⚠️ *[FALTA AGREGAR / POR DEFINIR]: El funcional debe precisar el catálogo de equipos técnicos (energía, climatización, generador).* |
| **Datos de Saneamiento Legal** | Bloque de texto | Solo lectura | Por especificar | ⚠️ *[FALTA AGREGAR / POR DEFINIR]: Precisar si se muestran referencias a título predial, ficha registral SUNARP o contrato de arrendamiento.* |

---

#### D. Pestaña 'Actividades' (Historial y Bitácora de Eventos)

| Componente / Columna | Tipo de Control | Comportamiento en Pantalla | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Tabla de Actividades** | Grilla interactiva | Lista cronológica descendente de eventos e intervenciones asociadas al código único. | ✅ Confirmado en sesión técnica. |
| **Fecha / Hora** | Columna de fecha | Muestra la fecha y hora de registro de cada intervención. | ✅ Verificado en flujo. |
| **Tipo de Actividad** | Columna de texto | Clasificación del evento (ej: `Mantenimiento Preventivo`, `Saneamiento Legal`, `Inspección TSS`, `Ficha FVT`, `Obra Civil`). | ✅ Verificado en flujo. |
| **Código Requerimiento / OT**| Columna de texto / enlace | Identificador del requerimiento u orden de trabajo vinculada. | ⚠️ *Definir si el código debe ser un hipervínculo navegable al módulo correspondiente.* |
| **Responsable / Contratista**| Columna de texto | Nombre de la entidad o persona que ejecutó la actividad. | ✅ Verificado en flujo. |
| **Estado de la Actividad** | Badge semántico | Situación de la intervención (`Finalizado`, `En Proceso`, `Observado`). | ✅ Verificado en flujo. |
| **Comentario / Detalle** | Columna de texto | Observaciones registradas durante la actividad. | ✅ Verificado en flujo. |
| **Alerta Lista Vacía** | Alerta informativa | Despliega `MSG-SIT-INF-003` si el sitio no cuenta con actividades registradas. | ✅ Confirmado en requerimiento. |

---

### 3.4 Fuera de Alcance para esta HU

> 🚫 **Exclusiones Explícitas:**  
> - La edición, modificación o guardado de datos y atributos técnicos desde esta pantalla (la ficha es de visualización pura).  
> - La creación o alta de nuevos sitios o reasignación de Códigos Únicos.  
> - La eliminación, edición o registro manual de nuevas actividades u órdenes de trabajo dentro de la pestaña "Actividades".  
> - La generación y descarga de expedientes MTC o Fichas Técnicas reguladas (pertenecientes al módulo Cell Inventory).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeadas formalmente desde el catálogo del repositorio `01_glosario/reglas_negocio/sites_inventory.md`)*

| Código SSOT | Nombre Oficial de la Regla | Condición Funcional en esta HU | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Permisos de Acceso, Segregación y Confidencialidad por Empresa** | El usuario debe contar con rol activo con permisos de lectura sobre el inventario (`Sites Inventory`). Los contratistas externos solo pueden consultar sitios de su empresa titular. *(Ref. borrador: RN-SIT-005).* | ⚠️ *Precisar matriz RBAC para perfiles con acceso exclusivo a pestañas específicas si aplicara.* |
| **`RN-SIT-009`** | **Validación de Existencia de Código Único en Consulta** | Si el parámetro en ruta URL (`/uniquecodes/{codigo_unico}`) no existe en la base de datos o está dado de baja definitiva sin registro disponible, el sistema debe bloquear la carga, emitir `MSG-SIT-ERR-004` y facilitar el regreso al listado general. *(Ref. borrador: RN-SIT-006).* | ✅ Validado. Homologado formalmente a `RN-SIT-009` para evitar colisiones en glosario. |
| **`RN-SIT-010`** | **Navegación Reactiva y Persistencia de Contexto por Pestañas** | La alternancia entre pestañas (Información Básica, Torre, Propietario, Actividades) debe realizarse sin recargar la página completa (SPA/Microfrontend), manteniendo en memoria el contexto del sitio consultado. *(Ref. borrador: RN-SIT-007).* | ✅ Validado. Homologado formalmente a `RN-SIT-010`. |
| **`RN-SIT-011`** | **Auditoría de Acceso y Consulta de Ficha Técnica** | Todo acceso y visualización de la ficha técnica de un sitio debe registrarse en los logs de auditoría interna (usuario, timestamp, IP, código consultado y pestañas visualizadas). *(Ref. borrador: RN-SIT-008).* | ⚠️ *Definir si se audita cada cambio de pestaña individual o una única entrada por sesión de consulta.* |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Alineado con el catálogo oficial `01_glosario/dominios/sites_inventory.md`)*

- **Indicador de Carga / Spinner:** `MSG-SIT-INF-004`  
  *Texto oficial:* `"Cargando información técnica del sitio..."`  
  *Contexto:* Indicador visual reactivo desplegado mientras el microservicio backend responde la trama técnica del sitio.

- **Mensaje de Error (Sitio inexistente):** `MSG-SIT-ERR-004` *(Homologación formal de `MSG-ERR-SIT-001` del borrador)*  
  *Texto oficial:* `"El sitio con Código Único {codigo_unico} no existe o no se encuentra disponible en el inventario."`  
  *Contexto:* Desplegado cuando el parámetro de ruta en la URL no corresponde a ningún sitio válido en la base de datos.

- **Mensaje de Advertencia / Informativo (Sin actividades registradas):** `MSG-SIT-INF-003` *(Homologación formal de `MSG-INF-SIT-002` del borrador)*  
  *Texto oficial:* `"No se registran actividades u órdenes de trabajo asociadas a este sitio."`  
  *Contexto:* Desplegado en el cuerpo de la pestaña "Actividades" cuando la consulta de bitácora no retorna registros históricos.

- **Mensaje de Error General de Recuperación:** `MSG-SIT-ERR-002`  
  *Texto oficial:* `"No fue posible recuperar la información del inventario de sitios. Por favor, intente nuevamente."`  
  *Contexto:* Fallo de comunicación o indisponibilidad del servicio de inventario.

- ⚠️ **Mensajes pendientes de definición funcional:**  
  - *Definir si se presentará un mensaje de confirmación al presionar "Volver al listado" o si la redirección es directa e inmediata.*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Grilla de Códigos Únicos con Menú Contextual Abierto sobre Fila 8 ("Ver Detalle")
* **Archivo local:** [`assets/HU-SIT-002-ref01-grilla-accion-ver-detalle.png`](assets/HU-SIT-002-ref01-grilla-accion-ver-detalle.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en evidencia técnica):**  
  Muestra la grilla general de Códigos Únicos en `/uniquecodes/#!`. En la fila 8 (sitio `AR00863`), se observa el menú contextual desplegado con la opción activa "Ver Detalle", que constituye el punto de entrada a este requerimiento.

### Referencia Visual 02: Vista de Información Básica (Fieldsets 1, 2, 3 y 4)
* **Archivo local:** [`assets/HU-SIT-002-ref02-detalle-informacion-basica.png`](assets/HU-SIT-002-ref02-detalle-informacion-basica.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en evidencia técnica):**  
  Vista principal de la ficha técnica en `/uniquecodes/AR00863` con la pestaña "Información Básica" activa por defecto, conteniendo los fieldsets de datos generales, ubicación departamental/provincial/distrital, coordenadas geográficas y fechas operativas en modo solo lectura.

### Referencia Visual 03: Vista de Pestaña "Torre"
* **Archivo local:** [`assets/HU-SIT-002-ref03-detalle-tab-torre.png`](assets/HU-SIT-002-ref03-detalle-tab-torre.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en evidencia técnica):**  
  Pestaña "Torre" desplegada, mostrando los campos de tipo de estructura, altura en metros, titularidad Integratel/tercero y responsables de instalación y mantenimiento estructural.

### Referencia Visual 04: Vista de Pestaña "Propietario" / Infraestructura
* **Archivo local:** [`assets/HU-SIT-002-ref04-detalle-tab-propietario.png`](assets/HU-SIT-002-ref04-detalle-tab-propietario.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en evidencia técnica):**  
  Pestaña "Propietario" detallando el propietario del servicio (`TDP`), titular de la infraestructura y el indicador de instalación pública.

### Referencia Visual 05: Vista de Pestaña "Actividades"
* **Archivo local:** [`assets/HU-SIT-002-ref05-detalle-tab-actividades.png`](assets/HU-SIT-002-ref05-detalle-tab-actividades.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en evidencia técnica):**  
  Pestaña "Actividades" presentando la tabla cronológica de eventos, órdenes de trabajo y solicitudes de saneamiento asociadas al código `AR00863`.

### Referencia Técnica Primaria:
* **Grabación Chrome DevTools:** `ver_detalle_sitio_informacion_basica.json`  
  *(Fuente de la traza de interacción, llamadas de red y comportamiento SPA).*

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Ficha de Detalle):** `https://siteinventory.plandeobras.com/uniquecodes/AR00863`  
- **URL Origen (Grilla General):** `https://siteinventory.plandeobras.com/uniquecodes/#!`  
- **Grabación Técnica Asociada:** `ver_detalle_sitio_informacion_basica.json` (Chrome DevTools Recording)  
- **Módulo Legacy:** Sites Inventory / GESOSIS — Unique Codes  
- **Código de Sitio Utilizado en Prueba:** `AR00863` (Fila 8 de grilla general)  
- **Jira / Ticket Origen:** `⚠️ REQ-SIT-002 / JIRA-PENDIENTE` *(Por precisar por el Product Owner)*  
- **Figma / UX To-Be:** `⚠️ Pendiente de entrega por equipo de UX`  
- **Trazabilidad Funcional:** Vinculado a Épica `Sites Inventory`, dependiente de la grilla de consulta base `HU-SIT-001`.
