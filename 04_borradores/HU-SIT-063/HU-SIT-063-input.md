---
id: HU-SIT-063
title: Mantenimiento de Catálogos Maestros de B&S (Proyectos B&S, Contratos Marco y Preciarios de Renta por Torrero)
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-004
  - RN-SIT-005
  - RN-SIT-252
  - RN-SIT-288
  - RN-SIT-289
  - RN-SIT-290
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Fecha de Traspaso:** 2026-11-09  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-063`  
  *(✅ Dato Entregado — correspondiente al Mantenimiento de Catálogos Maestros de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` como la base de configuración paramétrica, contractual y financiera que gobierna la asignación de iniciativas y la tarificación no discrecional de infraestructura).*
- **Título de la Historia:** Mantenimiento de Catálogos Maestros de B&S (Proyectos B&S, Contratos Marco y Preciarios de Renta por Torrero)  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Mantenimiento / Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-CAT-MAE-BYS`, en las 9 capturas de pantalla de interfaces As-Is y en la lógica operativa del subdominio de B&S).*
- **Módulo Funcional:** `Mantenimiento` y `Búsqueda & Saneamiento` $\rightarrow$ Tres submódulos parametrizados:  
  1. **Catálogo de Proyectos B&S (`/maintance/name-projects-bys`):** Bandeja de iniciativas corporativas con paginación, filtro de selección múltiple por proyectos, panel lateral para el registro y modificación de nombres de proyectos con validación de unicidad (mínimo 3 caracteres), y ventana modal para el cambio de estado operativo (`Activo` / `Inactivo` mediante inactivación lógica sin pérdida de información histórica).  
  2. **Gestión de Contratos Marco por Empresa Torrera (`/maintance/contracts-marco-bys`):** Bandeja de acuerdos marco suscritos con empresas colaboradoras torreras con paginación, filtro de selección múltiple por empresa, panel lateral de configuración (empresa, número de contrato opcional, rango de fechas inicio/fin, tipo de construcción `Nuevo` o `Existente`, sub-modalidad de construcción dependiente `BTS` o `Coubicación Torrero`, y plazo en años), cálculo dinámico de vigencia temporal (`Vigente` / `No vigente`), regla de inactivación automática de acuerdos marco similares concurrentes y ventana modal de activación/inactivación.  
  3. **Preciario de Valores de Renta de Contratos Marco (`/searchsanitation/contracts-marco`):** Bandeja de consulta con filtros combinados (empresa, tipo de construcción, construcción, tipo de torre y clasificación estructural), grilla de tarifas expresadas en moneda nacional (Soles - PEN), panel lateral de consulta detallada de la ficha de renta y panel lateral de edición individual de tarifas pactadas (monto de oferta, rangos de altura mínima/máxima en metros y descripciones).  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):**  
  - Como **Administrador de Sites Inventory**: Con atribuciones y permisos de configuración funcional (`Listar proyectos bs`, `Crear proyectos bs`, `Editar proyectos bs`, `Inactivar proyectos bs`, `Listar contrato marco`, `Crear contrato marco`, `Editar contrato marco`, `Inactivar contrato marco`), para gestionar el catálogo unificado de proyectos corporativos y mantener actualizados los acuerdos marco con empresas torreras a nivel nacional.  
  - Como **Gestor de Contratos y Planificación B&S**: Con permisos de gestión tarifaria (`Listar valores renta`, `Crear valor renta`, `Editar valor renta`), para auditar y actualizar los precios de referencia de renta de infraestructura que alimentan la liquidación de contratos en las etapas de saneamiento y obra.  
  - Como **Usuario de Consulta / Auditor Operativo**: Con permisos de lectura en la plataforma, para verificar las tarifas contractuales vigentes y la vigencia temporal de los instrumentos marco celebrados.  
  *(✅ Roles y permisos verificados en el catálogo de perfiles y en las políticas de seguridad del sistema).*
- **Acción / Necesidad (Quiero):**  
  1. Acceder al submódulo **`PROYECTOS BYS`** desde el menú de Mantenimiento y:  
     - Visualizar la tabla de proyectos con información paginada en columnas `#`, `NOMBRE`, `ESTADO` (etiqueta verde `Activo` o roja `Inactivo`) y `ACCIONES`.  
     - Filtrar la lista mediante el selector de selección múltiple `Proyectos`.  
     - Presionar el botón superior **`+ CREAR`** para abrir el panel lateral `REGISTRAR PROYECTO`, ingresar el campo obligatorio `Nombre del proyecto` (validando un mínimo de 3 caracteres y unicidad en el sistema) y presionar **`GUARDAR`**.  
     - Presionar el icono de lápiz (**`Editar`**) para actualizar el nombre de un proyecto registrado.  
     - Presionar el icono de interruptor (**`Inactivar / Activar`**) para abrir la ventana modal de confirmación con el mensaje *"¿Está seguro que desea inactivar/activar?"* y conmutar su estado sin eliminar los registros históricos vinculados.  
  2. Acceder al submódulo **`CONTRATOS MARCO BYS`** desde el menú de Mantenimiento y:  
     - Visualizar la tabla de contratos marco con columnas `#`, `EMPRESA`, `NÚMERO CONTRATO`, `FECHA INICIO`, `FECHA FIN`, `TIPO CONSTRUCCIÓN`, `CONSTRUCCIÓN`, `PLAZO (AÑOS)`, `VIGENCIA` (etiqueta verde `Vigente` o roja `No vigente`) y `ACCIONES`.  
     - Filtrar los contratos por razón social mediante el selector de selección múltiple `Empresas`.  
     - Presionar el botón superior **`+ CREAR`** para desplegar el panel lateral `REGISTRAR CONTRATO MARCO` y capturar: `Empresa` (lista desplegable con buscador), `Número Contrato` (campo opcional alfanumérico), `Fecha Inicio Contrato` y `Fecha Fin Contrato` (selectores de fecha tipo calendario con validación cronológica), `Tipo Construcción` (lista desplegable: `Nuevo` [1] o `Existente` [2]), `Construcción` (lista desplegable dependiente: `BTS` si es Nuevo; `Coubicación Torrero` si es Existente) y `Plazo (años)` (campo numérico entero positivo).  
     - Presionar **`GUARDAR`** para que el sistema evalúe la vigencia automática respecto a la fecha actual, guarde el contrato y, si resulta vigente, inactive de forma automática y transparente cualquier contrato similar previo para la misma empresa, tipo y modalidad de construcción.  
     - Modificar o cambiar de estado un contrato marco mediante las opciones de acción asistidas por ventana modal de confirmación.  
  3. Acceder al submódulo **`VALORES DE RENTA DE CONTRATOS MARCO`** desde el menú de Búsqueda y Saneamiento y:  
     - Visualizar la consola de tarificación con panel superior de filtros plegables: `Empresa`, `Tipo de Construcción`, `Construcción`, `Tipo de Torre` y `Clasificación de Torre`.  
     - Consultar la grilla de precios detallando para cada registro: `#`, `EMPRESA`, `NÚMERO CONTRATO`, `TIPO CONSTRUCCIÓN`, `CONSTRUCCIÓN`, `TIPO TORRE`, `CLASIFICACIÓN TORRE`, `ALTURA MÍNIMA (m)`, `ALTURA MÁXIMA (m)`, `MONTO OFERTA PROV (S/.)` y `VIGENCIA CONTRATO`.  
     - Presionar el icono de ojo (**`Ver Detalle`**) para desplegar el panel lateral `DETALLE DE RENTA` con la ficha técnica completa en modo de solo lectura.  
     - Presionar el icono de lápiz (**`Editar`**) para abrir el panel lateral `EDITAR VALOR DE RENTA` y ajustar el `Tipo Torre`, `Clasificación Torre`, `Altura Mínima (m)`, `Altura Máxima (m)`, `Monto Oferta Prov (S/.)` y `Descripción`.  
     - Presionar **`GUARDAR`** para actualizar el valor tarifario vinculado al Contrato Marco rector.  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Centralizar la administración de catálogos paramétricos y reglas contractuales en una consola unificada, garantizando que las solicitudes de requerimiento de alta operen bajo iniciativas vigentes (`RN-SIT-288`), erradicando la ambigüedad en acuerdos marco con empresas colaboradoras mediante la regla de exclusividad de vigencia (`RN-SIT-289`) y proveyendo un preciario objetivo que bloquea alteraciones discrecionales en los cálculos de renta predial (`RN-SIT-252`, `RN-SIT-290`).  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia representa el **Núcleo de Parametrización y Gobierno de Catálogos Maestros** del subdominio de Búsqueda y Saneamiento dentro de la Épica **`HL-SIT-003` (HL-140)**, actuando como la base de configuración que soporta y condiciona la operación de las Etapas 1 a 8 (`HU-SIT-043` a `HU-SIT-059`):  
  1. **El Rol Estructurante del Catálogo de Proyectos (`RN-SIT-288`):**  
     Todo requerimiento de alta individual (`HU-SIT-043`, `HU-SIT-044`) o masivo (`HU-SIT-061`) nace vinculado forzosamente a un nombre de proyecto aprobado. La capacidad de activar o inactivar proyectos mediante inactivación lógica permite a la gerencia cerrar ciclos de despliegue anuales sin alterar la integridad histórica de los sitios que ya cursaron dicho plan.  
  2. **El Gobierno de Acuerdos Marco con Torreras (`RN-SIT-289`):**  
     Integratel celebra contratos marco a largo plazo con empresas de infraestructura pasiva (torreras como PTI, ATP, Torrecom, etc.). Cada contrato define plazos de ocupación (típicamente 10 años para sitios nuevos BTS y 5 años para coubicaciones) y periodos de vigencia. Para evitar colisiones jurídicas y tarifarias, el sistema aplica la regla de **inactivación automática de contratos similares**: solo puede existir un contrato marco activo y vigente para la misma torrera bajo la misma modalidad de construcción.  
  3. **El Preciario Oficial de Renta de Infraestructura (`RN-SIT-290` y `RN-SIT-252`):**  
     En la Etapa 5 de Gestión Administrativa (`HU-SIT-052`), el costo de renta de infraestructura no se digita a criterio del usuario; se autocompleta consultando la matriz de precios pactada en el Contrato Marco según la altura de torre y tipología estructural del candidato. Este submódulo permite a los gestores mantener actualizados dichos valores unitarios.  
  4. **Vinculación con el Flujo de Procesos Oficial:**  
     El procedimiento operativo de este mantenimiento está modelado en el diagrama de proceso oficial [`02_contexto/flujos/sites_inventory/mantenimiento_catalogos_maestros_bys.md`](../../02_contexto/flujos/sites_inventory/mantenimiento_catalogos_maestros_bys.md) (`FLUJO-SIT-CAT-MAE-BYS`) y articulado con el macro-flujo [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`).

- **Paso previo en la operación (✅ Entregado):**  
  El usuario con perfil administrativo o de gestión contractual inicia sesión con credenciales válidas en la plataforma y navega a través del menú lateral hacia las opciones `MANTENIMIENTO > PROYECTOS BYS`, `MANTENIMIENTO > CONTRATOS MARCO BYS` o `BÚSQUEDA & SANEAMIENTO > CONTRATOS MARCO` (Preciario).

- **Paso posterior en la operación (✅ Entregado):**  
  - Al crearse o reactivarse un Proyecto B&S, queda inmediatamente disponible en la lista de selección de los formularios de creación de Requerimientos de Alta (`HU-SIT-043`, `HU-SIT-044`).  
  - Al registrarse un Contrato Marco vigente, la empresa torrera queda habilitada para la recepción y designación de nuevos candidatos (`HU-SIT-046`).  
  - Al actualizarse una tarifa en el Preciario de Renta, los candidatos en etapa de Saneamiento Legal (`HU-SIT-052`) adoptan de forma transparente el nuevo valor contractual pactado al procesar su cálculo económico.

- **Premisa de Estado Operativo:**  
  - **Inalterabilidad de Sitios Históricos:** La inactivación de un proyecto o de un contrato marco jamás afecta el estado ni la operatividad de los sitios celulares que fueron dados de alta bajo dicho instrumento en el inventario general.  
  - **Exclusividad de Vigencia Contractual:** Para una terna dada (*Empresa*, *Tipo Construcción*, *Construcción*), el sistema solo permite un único Contrato Marco en estado `Vigente` activo simultáneamente (`RN-SIT-289`).  
  - **Integridad de Tarifa:** No se permite guardar tarifas de renta con importe menor a S/. 1.00 ni rangos de altura invertidos (donde altura mínima supere a la altura máxima).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Filtro Proyectos** | Selector de selección múltiple | No | Permite filtrar interactivamente la tabla de proyectos seleccionando una o múltiples iniciativas del catálogo. | ✅ Dato entregado. |
| **Botón + CREAR (Proyectos)** | Botón de acción principal | **Sí** | Despliega el panel lateral `REGISTRAR PROYECTO` con el formulario en blanco en modo de nuevo registro. | ✅ Dato entregado. |
| **Nombre del proyecto** | Campo de texto | **Sí** | Ingreso obligatorio del nombre de la iniciativa. Longitud mínima de 3 caracteres. El sistema valida unicidad global. | ✅ Dato entregado. |
| **Botón GUARDAR (Proyectos)** | Botón de confirmación | **Sí** | Valida los datos ingresados. Si se detecta un error de validación o coincidencia de nombre, muestra mensaje de advertencia. Si la operación es exitosa, muestra mensaje de confirmación (*"Guardado correctamente."*), limpia el formulario y actualiza la tabla. | ✅ Dato entregado. |
| **Tabla de Proyectos (#, Nombre, Estado, Acciones)** | Tabla de consulta paginada | No | Presenta la lista de proyectos (10 registros por página), etiqueta visual de estado (`Activo` en verde o `Inactivo` en rojo) y opciones de acción rápida (editar, activar/inactivar). | ✅ Dato entregado. |
| **Modal Inactivar/Activar Proyecto** | Ventana modal de confirmación | **Sí** | Muestra el identificador del proyecto, el nombre de la iniciativa y la pregunta interactiva *"¿Está seguro que desea inactivar/activar?"* con botones de confirmación y cancelación. | ✅ Dato entregado. |
| **Filtro Empresas (Contratos Marco)** | Selector de selección múltiple | No | Permite filtrar la tabla de contratos marco seleccionando una o varias empresas colaboradoras torreras. | ✅ Dato entregado. |
| **Botón + CREAR (Contratos Marco)**| Botón de acción principal | **Sí** | Despliega el panel lateral `REGISTRAR CONTRATO MARCO` en modo de nuevo registro. | ✅ Dato entregado. |
| **Empresa (Contrato Marco)** | Lista desplegable con búsqueda | **Sí** | Permite seleccionar la empresa colaboradora torrera activa del catálogo oficial. Obligatorio. | ✅ Dato entregado. |
| **Número Contrato** | Campo de texto alfanumérico | No | Permite ingresar el código o número administrativo del contrato marco suscrito (ej: `3300201587`). Campo opcional para admitir contratos en trámite administrativo, tal como opera en el sistema legacy As-Is. | ✅ Dato entregado. |
| **Fecha Inicio Contrato** | Selector de fecha tipo calendario | **Sí** | Permite seleccionar la fecha de inicio de vigencia contractual. Obligatorio. | ✅ Dato entregado. |
| **Fecha Fin Contrato** | Selector de fecha tipo calendario | **Sí** | Permite seleccionar la fecha de culminación de vigencia contractual. Valida que la fecha fin sea mayor o igual a la fecha de inicio. Obligatorio. | ✅ Dato entregado. |
| **Tipo Construcción (Contrato Marco)** | Lista desplegable | **Sí** | Opciones: `Nuevo` (código 1) y `Existente` (código 2). Su selección condiciona y actualiza automáticamente las opciones disponibles del campo `Construcción`. | ✅ Dato entregado. |
| **Construcción (Contrato Marco)** | Lista desplegable dependiente | **Sí** | Opciones dinámicas: si Tipo es `Nuevo` $\rightarrow$ `BTS` (código 1); si Tipo es `Existente` $\rightarrow$ `Coubicación Torrero` (código 2). Obligatorio. | ✅ Dato entregado. |
| **Plazo (años)** | Campo numérico entero | **Sí** | Ingreso de la duración contractual en años. Numérico entero positivo, máximo 50 años. Obligatorio. | ✅ Dato entregado. |
| **Badge Vigencia (Contratos Marco)** | Etiqueta visual de estado | No | Indicador visual calculado automáticamente por el sistema: `Vigente` (verde) si la fecha actual es menor o igual a la fecha fin, o `No vigente` (rojo) si la fecha actual es posterior a la fecha fin. | ✅ Dato entregado. |
| **Modal Inactivar/Activar Contrato Marco** | Ventana modal de confirmación | **Sí** | Muestra el identificador del contrato, la razón social de la empresa y la pregunta interactiva *"¿Está seguro que desea inactivar/activar?"*. | ✅ Dato entregado. |
| **Filtros Multicriterio (Preciario)**| Panel agrupador de filtros plegable | No | Agrupa selectores de búsqueda para: `Empresa`, `Tipo de Construcción`, `Construcción`, `Tipo de Torre` y `Clasificación de Torre`. | ✅ Dato entregado. |
| **Tabla de Valores de Renta** | Tabla de consulta paginada | No | Grilla con 10 registros por página con el detalle de tarificación en Soles (PEN) por cada combinación de torre y contrato marco. | ✅ Dato entregado. |
| **Panel: Detalle de Renta** | Panel lateral de consulta detallada | No | Ficha técnica estructurada de solo lectura que despliega: Número contrato, Fecha inicio/fin, Estado (etiqueta Vigente/No vigente), Plazo, Tipo construcción, Empresa, Clasificación Torre, Tipo Torre, Descripción y Precio en Soles. | ✅ Dato entregado. |
| **Tipo Torre (Edición Preciario)** | Lista desplegable | **Sí** | Selección de la tipología estructural de torre (Autosoportada, Monopolo, etc.). Obligatorio. | ✅ Dato entregado. |
| **Clasificación Torre (Edición Preciario)**| Lista desplegable | **Sí** | Selección de la clasificación física de torre (`Greenfield`, `Rooftop`, etc.). Obligatorio. | ✅ Dato entregado. |
| **Altura Mínima (m)** | Campo numérico decimal | **Sí** | Altura en metros con hasta 2 cifras decimales (mínimo 0.00). Obligatorio. | ✅ Dato entregado. |
| **Altura Máxima (m)** | Campo numérico decimal | **Sí** | Altura en metros con hasta 2 cifras decimales (mínimo 0.00). Valida que la altura máxima sea mayor o igual a la altura mínima. Obligatorio. | ✅ Dato entregado. |
| **Monto Oferta Prov (S/.)** | Campo de importe monetario decimal | **Sí** | Tarifa unitaria en Soles (PEN) con hasta 2 decimales. Valor mínimo permitido: S/. 1.00. Obligatorio. | ✅ Dato entregado. |
| **Descripción (Preciario)** | Campo de texto libre | No | Glosa o detalle aclaratorio opcional sobre la tarifa registrada. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**  
> - Generación, modificación o eliminación de Requerimientos de Alta individuales (`HU-SIT-043`, `HU-SIT-044`).  
> - Carga masiva en lote de matrices de preciarios mediante plantillas de Excel, la cual se gestiona a través del motor masivo en 3 pasos (`HU-SIT-061` / Preciarios de Contrato Marco).  
> - Negociación o alteración directa de condiciones de renta pactadas dentro de la ficha de un candidato específico en etapa de Saneamiento Legal (`HU-SIT-052`).  
> - Creación o mantenimiento de empresas colaboradoras en el catálogo general corporativo, el cual pertenece al ámbito transversal de administración de seguridad y proveedores.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeadas rigurosamente contra el catálogo central de `01_glosario/reglas_negocio/`)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Identificación y Trazabilidad de Registros** | Todo registro de proyecto, contrato marco y valor de renta debe contar con un código identificador numérico correlativo irrepetible y registro de auditoría con fecha de creación y última modificación. | ✅ Validado. |
| **`RN-GLO-002`** | **Control de Acceso y Roles de Usuario** | El usuario debe contar con sesión activa y perfil autorizado con permisos asignados para cada operación (`Listar proyectos bs`, `Crear proyectos bs`, `Editar proyectos bs`, `Inactivar proyectos bs`, `Listar contrato marco`, `Crear contrato marco`, `Editar contrato marco`, `Inactivar contrato marco`, `Listar valores renta`, `Crear valor renta`, `Editar valor renta`). Si no dispone del permiso correspondiente, la opción permanece oculta o el sistema restringe el acceso. | ✅ Validado. |
| **`RN-GLO-004`** | **Actualización Dinámica de Consultas e Interfaz** | El sistema actualiza de manera dinámica la lista de proyectos, valida la unicidad de nombres y procesa los contratos marco sin necesidad de recargar la pantalla completa, garantizando agilidad operativa para el usuario. | ✅ Validado. |
| **`RN-SIT-005`** | **Segregación de Visibilidad y Edición por Perfil** | La administración de catálogos maestros es de competencia exclusiva del personal interno autorizado de Integratel. Las empresas colaboradoras externas (contratistas y torreras) tienen restringido de forma absoluta el acceso a la modificación de proyectos, contratos marco y matrices de precios. | ✅ Validado. |
| **`RN-SIT-252`** | **Autocompletado y Gobernanza de Tarifa de Infraestructura** | Las tarifas configuradas en el Preciario de Valores de Renta son consumidas de forma vinculante y no discrecional en la etapa de Saneamiento y Renta (`HU-SIT-052`) al cruzar Empresa Torrera, Contrato Marco vigente, Tipo de Construcción, Tipo y Clasificación de Torre y Altura de la estructura. | ✅ Validado. |
| **`RN-SIT-288`** | **Gobernanza y Administración del Catálogo de Proyectos B&S** | 1) Nombre obligatorio, mínimo 3 caracteres y unívoco a nivel global. 2) Inactivación lógica preservando la trazabilidad de solicitudes históricas en curso. 3) Exclusión inmediata de proyectos inactivos en nuevos requerimientos de alta (`HU-SIT-043`). 4) Restitución operativa inmediata al reactivar un proyecto inactivo. 5) La inactivación se ejecuta directamente sin restricción por solicitudes previas en curso, tal como opera en el sistema legacy As-Is. | ✅ Validado. |
| **`RN-SIT-289`** | **Gobernanza de Contratos Marco y Exclusividad de Vigencia** | 1) Parámetros obligatorios: Empresa, Rango Fechas (`Fecha Fin >= Fecha Inicio`), Tipo Construcción (`Nuevo / Existente`), Construcción dependiente (`BTS / Coubicación`) y Plazo en años (máx. 50). Número de contrato opcional. 2) Vigencia automática dinámica contra la fecha actual del sistema. 3) Regla de exclusividad e inactivación automática de similares: al guardar un contrato vigente, se inactivan automáticamente otros contratos de la misma empresa, tipo y modalidad de construcción de forma transparente, tal como opera en el sistema legacy As-Is. 4) Sincronización de la modalidad de construcción en las tarifas vinculadas. | ✅ Validado. |
| **`RN-SIT-290`** | **Administración y Gobernanza del Preciario de Valores de Renta** | 1) Toda tarifa debe estar asociada obligatoriamente a un Contrato Marco existente. 2) Discriminación por Tipo de Torre, Clasificación, Alturas mínima/máxima en metros (decimales no negativos, máx $\ge$ mín). 3) Importe de tarifa exclusivamente en moneda nacional (Soles - PEN) con hasta dos decimales y valor mínimo de S/. 1.00. 4) Vínculo vinculante con etapa de Saneamiento y Renta (`RN-SIT-252`). | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito al Guardar/Actualizar Proyecto:** `MSG-SIT-SUC-028`  
  *Texto oficial:* *"Guardado correctamente."* / *"El proyecto #{id} ha sido activado correctamente."*
- **Mensaje de Éxito al Guardar Contrato Marco:** `MSG-SIT-SUC-029`  
  *Texto oficial:* *"Guardado correctamente contrato marco #{id}."* / *"Actualizado correctamente contrato marco #{id}."*
- **Mensaje de Éxito al Inactivar/Activar Contrato Marco:** `MSG-SIT-SUC-030`  
  *Texto oficial:* *"El contrato marco #{id} ha sido inactivado correctamente."* / *"El contrato marco #{id} ha sido activado correctamente."*
- **Mensaje de Éxito al Guardar Valor de Renta:** `MSG-SIT-SUC-031`  
  *Texto oficial:* *"Guardado correctamente."*
- **Mensajes de Confirmación (Ventana Modal):**
  - `MSG-SIT-CNF-012`: *"¿Está seguro que desea inactivar?"*  
    *Acciones:* `[Aceptar]` / `[Cancelar]`
  - `MSG-SIT-CNF-013`: *"¿Está seguro que desea activar?"*  
    *Acciones:* `[Aceptar]` / `[Cancelar]`
- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-047`: *"El nombre del proyecto es requerido"* (Validación campo vacío).
  - `MSG-SIT-ERR-048`: *"El nombre del proyecto debe tener al menos 3 caracteres"* (Validación longitud mínima).
  - `MSG-SIT-ERR-049`: *"El nombre del proyecto ya se encuentra registrado."* (Aviso de nombre duplicado en proyectos).
  - `MSG-SIT-ERR-050`: *"La empresa es requerida"* (Validación empresa no seleccionada en contrato marco).
  - `MSG-SIT-ERR-051`: *"El tipo construcción es requerido"* (Validación tipo construcción no seleccionado).
  - `MSG-SIT-ERR-052`: *"La construcción es requerida"* (Validación sub-modalidad construcción no seleccionada).
  - `MSG-SIT-ERR-053`: *"La fecha de inicio contrato es obligatoria"* (Validación fecha inicio no seleccionada).
  - `MSG-SIT-ERR-054`: *"La fecha de fin de contrato es obligatoria"* (Validación fecha fin no seleccionada).
  - `MSG-SIT-ERR-055`: *"El plazo es requerido"* (Validación plazo en años vacío).
  - `MSG-SIT-ERR-056`: *"El monto debe ser un numero decimal con maximo dos decimales."* (Validación formato tarifa en preciario).
  - `MSG-SIT-ERR-057`: *"La altura minima debe ser un numero decimal con maximo dos decimales."* (Validación altura mínima).
  - `MSG-SIT-ERR-058`: *"La altura maxima debe ser un numero decimal con maximo dos decimales."* (Validación altura máxima).
  - `MSG-SIT-ERR-059`: *"No existe el ID contrato marco {id_contrato_marco}"* (Aviso de contrato marco no encontrado al asociar tarifa).
  - `MSG-SIT-ERR-060`: *"Acción denegada !"* (Bloqueo por falta de permisos de usuario).
  - `MSG-SIT-ERR-061`: *"Algo salió mal, por favor intente nuevamente."* (Mensaje de contingencia ante error no controlado).
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-SIT-ERR-062`: *"La fecha de fin de contrato debe ser posterior o igual a la fecha de inicio."* (Sugerido para validación de coherencia temporal antes del guardado).
  - `MSG-SIT-ERR-063`: *"La altura máxima debe ser mayor o igual a la altura mínima."* (Sugerido para prevenir rangos de altura invertidos en el preciario).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja As-Is del Catálogo de Proyectos B&S
* **Archivo local:** [`assets/listado_catalogo_proyectos_busqueda_saneamiento.png`](assets/listado_catalogo_proyectos_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla de la bandeja del catálogo `PROYECTOS BYS` en la ruta `/maintance/name-projects-bys`:
  - Barra superior con título `PROYECTOS BYS`, selector de selección múltiple de búsqueda `Proyectos` y botón azul de acción principal `+ CREAR`.
  - Tabla de resultados con columnas: `#` (identificador correlativo numérico), `NOMBRE` (denominación de la iniciativa, ej: `2024 MOVIL RED`, `PLAN OBRAS 2024`, `PUNTO DE INTERES`), `ESTADO` (etiqueta visual verde `Activo` o roja `Inactivo`), y `ACCIONES` (icono de lápiz para editar e interruptor interactivo para alternar estado).
  - Paginador inferior con selector de páginas y totalizador de registros.
* **Comportamiento esperado en el nuevo sistema:** Mantener la experiencia de consulta paginada con filtrado instantáneo según el texto digitado.

### Referencia Visual 02: Formulario Lateral Deslizable de Registro de Proyecto B&S
* **Archivo local:** [`assets/formulario_registro_catalogo_proyectos_busqueda_saneamiento.png`](assets/formulario_registro_catalogo_proyectos_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura del panel lateral derecho desplegado al pulsar `+ CREAR`:
  - Título superior: `REGISTRAR PROYECTO` con botón de cierre (✕).
  - Recuadro agrupador conteniendo el campo: `Nombre del proyecto` (campo de texto obligatorio con texto orientador).
  - Pie del panel con botón de acción principal `GUARDAR` alineado a la derecha, con indicador visual de proceso al guardar.
* **Comportamiento esperado en el nuevo sistema:** Replicar el panel lateral de captura con validaciones inmediatas para longitud mínima de 3 caracteres y unicidad.

### Referencia Visual 03: Diálogo Modal de Inactivación de Proyecto B&S
* **Archivo local:** [`assets/modal_inactivar_catalogo_proyectos_busqueda_saneamiento.png`](assets/modal_inactivar_catalogo_proyectos_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de la ventana modal de confirmación al presionar la acción de inactivar sobre un proyecto activo:
  - Cabecera: Identificador del proyecto seleccionado (ej: `PROYECTO #13`).
  - Tarjeta contenedora con el nombre del proyecto (ej: `2024 MOVIL RED`) y la pregunta: `¿Esta seguro que desea inactivar ?`.
  - Botón de acción `Aceptar` para ejecutar la inactivación lógica sin borrar el histórico.
* **Comportamiento esperado en el nuevo sistema:** Estandarizar el diseño de ventanas modales con soporte para confirmación de reactivación y botón de cancelación explícito.

### Referencia Visual 04: Bandeja As-Is de Gestión de Contratos Marco por Empresa Torrera
* **Archivo local:** [`assets/listado_contratos_marco_busqueda_saneamiento.png`](assets/listado_contratos_marco_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla de la bandeja de contratos marco en la ruta `/maintance/contracts-marco-bys`:
  - Barra superior con título `CONTRATOS MARCO BYS`, filtro desplegable `Empresas` y botón de acción principal `+ CREAR`.
  - Grilla de resultados con columnas: `#`, `EMPRESA` (razón social, ej: `PTI PERU S.A.C.`, `ANDES TOWER ASSOCIATES`, `TORRES UNIDAS`), `NÚMERO CONTRATO` (ej: `3300201587`), `FECHA INICIO`, `FECHA FIN`, `TIPO CONSTRUCCIÓN` (`Nuevo` o `Existente`), `CONSTRUCCIÓN` (`BTS` o `Coubicación Torrero`), `PLAZO (AÑOS)` (ej: `10` o `5`), `VIGENCIA` (etiqueta verde `Vigente` o roja `No vigente`) y columna de `ACCIONES` (lápiz para edición e icono para cambio de estado).
* **Comportamiento esperado en el nuevo sistema:** Conservar la grilla con ordenamiento por columnas y filtros reactivos según la empresa del usuario.

### Referencia Visual 05: Formulario Lateral Deslizable de Registro de Contrato Marco
* **Archivo local:** [`assets/modal_formulario_registro_contratos_marco_busqueda_saneamiento.png`](assets/modal_formulario_registro_contratos_marco_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura del formulario en panel lateral para alta de contrato marco (`REGISTRAR CONTRATO MARCO`):
  - Distribución de dos columnas con controles: `Empresa` (lista desplegable con buscador), `Número Contrato` (texto alfanumérico opcional), `Fecha Inicio Contrato` y `Fecha Fin Contrato` (selectores de fecha tipo calendario), `Tipo Construcción` (lista desplegable: Nuevo/Existente), `Construcción` (lista desplegable dependiente: BTS/Coubicación Torrero) y `Plazo` (numérico entero en años).
  - Botón de acción principal `GUARDAR` en la esquina inferior derecha.
* **Comportamiento esperado en el nuevo sistema:** Implementar selección en cascada entre Tipo Construcción y Construcción con validación cronológica de fechas.

### Referencia Visual 06: Diálogo Modal de Inactivación de Contrato Marco
* **Archivo local:** [`assets/modal_inactivar_contratos_marco_busqueda_saneamiento.png`](assets/modal_inactivar_contratos_marco_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de la ventana modal de confirmación:
  - Cabecera: `CONTRATO MARCO #4`.
  - Recuadro con la razón social de la empresa torrera (ej: `PTI PERU S.A.C.`) y la interrogante: `¿Esta seguro que desea inactivar ?`.
  - Botón de acción `Aceptar`.
* **Comportamiento esperado en el nuevo sistema:** Mantener el diálogo modal de confirmación con registro de auditoría de la inactivación.

### Referencia Visual 07: Bandeja As-Is del Preciario de Valores de Renta de Contratos Marco
* **Archivo local:** [`assets/listado_valores_renta_contratos_marco_busqueda_saneamiento.png`](assets/listado_valores_renta_contratos_marco_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla de la consola del Preciario en `/searchsanitation/contracts-marco`:
  - Panel superior de filtros: Selectores para `Empresa`, `Tipo de Construcción`, `Construcción`, `Tipo de Torre` y `Clasificación de Torre`.
  - Tabla de resultados con cabeceras: `#`, `EMPRESA`, `NÚMERO CONTRATO`, `TIPO CONSTRUCCIÓN`, `CONSTRUCCIÓN`, `TIPO TORRE` (ej: `AUTOSOPORTADA`, `MONOPOLO`, `VENTADA`), `CLASIFICACIÓN TORRE` (ej: `GREENFIELD`, `ROOFTOP`), `ALTURA MÍNIMA`, `ALTURA MÁXIMA`, `MONTO OFERTA PROV (S/.)` (ej: `4500.00`), `VIGENCIA CONTRATO` (etiqueta `Vigente`/`No vigente`) y `ACCIONES` (ojo para Ver Detalle y lápiz para Editar).
* **Comportamiento esperado en el nuevo sistema:** Mantener la matriz de tarificación con soporte para exportación a hoja de cálculo y filtrado multicriterio.

### Referencia Visual 08: Panel Lateral As-Is de Detalle de Renta (Ficha Técnica)
* **Archivo local:** [`assets/modal_detalle_valores_renta_contratos_marco_busqueda_saneamiento.png`](assets/modal_detalle_valores_renta_contratos_marco_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura del panel lateral desplegado al pulsar la acción `Ver Detalle`:
  - Título superior: `DETALLE DE RENTA` en mayúsculas y línea divisoria.
  - Distribución de 3 columnas con datos informativos de solo lectura: `Numero contrato`, `Fecha Inicio Contrato`, `Fecha Fin Contrato`, `Estado` (etiqueta verde `Vigente`), `Plazo` (ej: `10 (años)`), `Tipo construcción` (ej: `Nuevo`), `Empresa (Razon Social)` (ej: `ANDES TOWER ASSOCIATES`), `Clasificación Torre` (`GREENFIELD`), `Tipo Torre` (`AUTOSOPORTADA`), `Descripción` y `Precio(soles)` formateado con moneda nacional (ej: `S/. 4,500.00`).
* **Comportamiento esperado en el nuevo sistema:** Presentar la ficha técnica consolidada con tipografía legible y formato estándar de moneda peruana (Soles).

### Referencia Visual 09: Formulario Lateral Deslizable de Edición Individual de Valor de Renta
* **Archivo local:** [`assets/modal_editar_individual_valores_renta_contratos_marco_busqueda_saneamiento.png`](assets/modal_editar_individual_valores_renta_contratos_marco_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura del panel lateral derecho para edición individual de tarifas:
  - Título: `VALOR DE RENTA #ID`.
  - Campos de entrada: `Tipo Torre` (lista desplegable), `Clasificación Torre` (lista desplegable), `Altura Mínima (m)` (campo numérico), `Altura Máxima (m)` (campo numérico), `Monto Oferta Prov (S/.)` (campo de precio en Soles) y `Descripción` (campo de texto libre opcional).
  - Botón de acción principal `GUARDAR`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la edición ágil de tarifas con validaciones matemáticas en tiempo real (mínimo $\le$ máximo).

### Referencia Visual 10: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be si el equipo de diseño funcional genera un prototipo que unifique los tres catálogos en una consola centralizada de configuración con pestañas de navegación horizontal.

---

## 7. Referencias Documentales y Trazabilidad

- **Diagrama de Proceso E2E Oficial:** [`02_contexto/flujos/sites_inventory/mantenimiento_catalogos_maestros_bys.md`](../../02_contexto/flujos/sites_inventory/mantenimiento_catalogos_maestros_bys.md) (`FLUJO-SIT-CAT-MAE-BYS`).
- **Macro-Flujo de Búsqueda y Saneamiento:** [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`).
- **Ficha Maestra de Descomposición de Épica:** Épica Madre `HL-SIT-003` (proceso macro `HL-140` en `02_contexto/matriz_procesos_operaciones.csv` y fila `HU-SIT-063` en `02_contexto/matrices/matriz_sites_inventory.csv`).
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-005`, `RN-SIT-252`, `RN-SIT-288`, `RN-SIT-289`, `RN-SIT-290`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`, `RN-GLO-004`).
- **Glosario de Términos del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).
- **Historias de Usuario Relacionadas:**
  - `HU-SIT-043` / `HU-SIT-044`: Creación Individual de Requerimientos de Alta (consumidores del Catálogo de Proyectos B&S).
  - `HU-SIT-045`: Bandeja de Gestión de Requerimientos de Alta.
  - `HU-SIT-046`: Recepción y Designación de Sitios (validador de Contrato Marco vigente).
  - `HU-SIT-052`: Registro de Saneamiento Legal, Renta y Contratos (consumidor mandatario del Preciario de Valores de Renta).
  - `HU-SIT-060`: Bandeja Histórica de Seguimiento E2E y Ficha Consolidada.
  - `HU-SIT-061`: Motor de Importación Masiva en 3 Pasos (carga masiva de Valores de Renta).
- **URL Sistema Actual (Legacy):**
  - Catálogo de Proyectos: `https://hublean.telefonica.com.pe/maintance/name-projects-bys`
  - Contratos Marco: `https://hublean.telefonica.com.pe/maintance/contracts-marco-bys`
  - Preciario de Valores de Renta: `https://hublean.telefonica.com.pe/searchsanitation/contracts-marco`
- **Jira / Requerimiento Origen:** `PROJ-SIT-BYS-CAT-063 / EPIC-HL-SIT-003`
- **Figma / UX:** ⚠️ `[FALTA AGREGAR / POR DEFINIR]`
