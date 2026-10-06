---
id: HU-SIT-002
title: Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-003
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-009
  - RN-SIT-010
  - RN-SIT-011
status: Validado_Funcional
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
- **Rol de Usuario (Como):** Usuario autenticado con rol `Operaciones`, `Administrador`, `Planning`, `Legal`, `Implementador` o `Contratista (EECC)` que cuente con la capacidad oficial `"Visualizar Codigo Unico"`.  
  *(✅ [Dato Entregado / Resuelto]: Matriz de perfiles y capacidades RBAC formalmente definida en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md)).*
- **Acción / Necesidad (Quiero):** Acceder a la información detallada de un sitio específico a partir de la grilla de Códigos Únicos mediante la opción "Ver Detalle", navegando de forma reactiva entre sus pestañas de Información Básica, Torre, Propietario / Infraestructura y Actividades.  
  *(✅ Definido a partir del flujo de operación verificado).*
- **Valor / Beneficio (Para):** Consultar, auditar y validar los atributos técnicos maestros, datos del soporte estructural e historial de intervenciones del sitio (ej: código `TU00112`) en modo solo lectura, garantizando la integridad de los datos sin riesgo de alteración accidental antes de emitir órdenes de trabajo o aprobaciones de mantenimiento.  
  *(✅ Valor operativo y de control de riesgo confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En las operaciones de telecomunicaciones y despliegue de infraestructura, los gestores de operaciones e implementación requieren auditar frecuentemente la información técnica consolidada de un sitio registrado para verificar su condición operativa, titularidad, tipo de torre y trabajos ejecutados antes de emitir órdenes de trabajo, autorizar mantenimientos o gestionar regularizaciones prediales. La consulta centralizada evita dispersión de datos y previene errores en obra.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario autenticado accede al módulo de Códigos Únicos (`https://siteinventory.plandeobras.com/uniquecodes/#!`).
  2. Visualiza la grilla general de sitios (con paginación y filtros operativos).
  3. Identifica el registro objetivo (en la evidencia de sesión: fila 8 correspondiente al sitio `TU00112`).
  4. Despliega el menú contextual de acciones por fila (icono kebab / tres puntos verticales `⋮`).
  5. Selecciona la opción **"Ver Detalle"**, la cual ejecuta la redirección hacia la ficha técnica en la ruta `/uniquecodes/{codigo_unico}` (ej: `/uniquecodes/TU00112`).

- **Paso posterior en la operación (✅ Entregado):**  
  - Tras auditar los bloques de información básica, características de la torre, datos de propietario y bitácora de actividades, el operador puede retornar a la grilla general mediante la barra de navegación/breadcrumb.  
  - ✅ Solo es visual como visor de consulta: la ficha técnica no cuenta con accesos directos ("deep linking") para iniciar trámites derivados sobre el sitio consultado (ej: no cuenta con botón "Solicitar Mantenimiento" ni "Iniciar Baja").

- **Premisa de Estado Operativo y Modo de Visualización (✅ Entregado):**  
  - El sitio debe encontrarse previamente registrado en el inventario con un Código Único válido (ej: `TU00112`).
  - La visualización de la ficha técnica en esta historia es estrictamente de **solo lectura (consulta)** para este perfil, no admitiendo edición de campos ni reasignación de códigos dentro de esta pantalla.
  - El acceso a la visualización de la ficha técnica completa y sus cuatro pestañas está gobernado por el permiso base `Visualizar Codigo Unico` del catálogo oficial de seguridad. No aplican restricciones ni bloqueos de acceso por pestañas específicas en modo consulta/solo lectura (la segregación granular por pestañas rige exclusivamente para la edición en `HU-SIT-004`).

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
3. **Tab 3 - Propietario:** Estructurada en 6 subsecciones: Términos Contractuales, Infraestructura, Piso, Servidumbre de Paso, Suministro Eléctrico y Espacio Adicional.
4. **Tab 4 - Actividades:** Pestaña organizada en dos secciones principales: 'Registro de actividades' (contenedor de historial/eventos que en el sistema legacy opera como visor sin grilla de datos y despliega el estado informativo 'Sin datos registrados.') y 'Documentos' (contenedor de gobierno documental condicionado por el permiso RBAC 'Ver Documentos', mostrando advertencia restrictiva ante la ausencia de privilegios).

---

### 3.3 Matriz de Controles e Información Inspeccionada en la Ficha

#### A. Pestaña 'Información Básica' (Fieldsets de Datos Maestros)

| Campo / Control | Tipo de Control | Modo | Valor de Referencia (TU00112) | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Estado Global** | Badge semántico | Solo lectura | `ACTIVO` | ✅ Confirmado en grabación. |
| **Operatividad Global** | Badge semántico | Solo lectura | `OPERATIVO` | ✅ Confirmado en grabación. |
| **Tráfico Móvil** | Indicador visual de color (verde/rojo) | Solo lectura | `Verde` (Tráfico Activo) | ✅ Confirmado en sesión técnica. |
| **Reubicación** | Toggle / Switch (deshabilitado) | Solo lectura | `No` (Inactivo) | ✅ Confirmado en sesión técnica. |
| **Código único / Código único (Anterior)** | Campo de texto | Solo lectura | `TU00112` / `-` | ✅ Confirmado en grabación. |
| **Nombre de Estación** | Campo de texto | Solo lectura | `OCONA_REEM` | ✅ Confirmado en grabación. |
| **Tipo de estacion** | Campo de texto | Solo lectura | `EBC` | ✅ Confirmado en grabación. |
| **Fecha de Baja de Sitio** | Campo de fecha | Solo lectura | `-` (No aplica) | ✅ Confirmado en sesión técnica. |
| **Tipo Servicio** | Campo de texto | Solo lectura | `Móvil` | ✅ Confirmado en sesión técnica. |
| **Propietario Servicio** | Campo de texto | Solo lectura | `TDP` | ✅ Confirmado en sesión técnica. |
| **Codigo del MTC** | Campo de texto | Solo lectura | `MTC-00112` | ✅ Confirmado en sesión técnica. |
| **Medio TX** | Campo de texto | Solo lectura | `Microondas` | ✅ Confirmado en sesión técnica. |
| **Vendor Equipo** | Campo de texto | Solo lectura | `HUAWEI` | ✅ Confirmado en sesión técnica. |
| **Estado de Requerimiento de Alta** | Badge semántico | Solo lectura | `Finalizado Implementacion` | ✅ Catálogo definido: `Por asignar`, `Asignado`, `En Proceso B&S`, `Finalizado B&S`, `En Proceso de Implementacion`, `Finalizado Implementacion`, `Trunco en B&S`, `Trunco en Implementacion`. |
| **Ultima Fecha de Trafico registrado** | Campo de fecha | Solo lectura | `20/04/2021` | ✅ Confirmado en grabación. |
| **Fecha Inicial de Puesta En servicio** | Campo de fecha | Solo lectura | `15/04/2021` | ✅ Confirmado en grabación. |
| **Subtipo (EBC)** | Campo de texto | Solo lectura | `Estación Base Celular` | ✅ Confirmado en sesión técnica. |
| **Fecha Trunco** | Campo de fecha | Solo lectura | `-` (No aplica) | ✅ Confirmado en sesión técnica. |
| **Dirección** | Campo de texto | Solo lectura | `CALLE PRINCIPAL S/N - PREDIO EL CARMEN` | ✅ Confirmado en grabación. |
| **Latitud** | Campo numérico decimal | Solo lectura | `-16.425120` | ✅ Confirmado en grabación. |
| **Longitud** | Campo numérico decimal | Solo lectura | `-73.104580` | ✅ Confirmado en grabación. |
| **Departamento** | Campo de texto | Solo lectura | `AREQUIPA` | ✅ Confirmado en grabación. |
| **Provincia** | Campo de texto | Solo lectura | `CAMANA` | ✅ Confirmado en grabación. |
| **Distrito** | Campo de texto | Solo lectura | `OCONA` | ✅ Confirmado en grabación. |
| **Centro Poblado** | Campo de texto | Solo lectura | `OCONA` | ✅ Confirmado en sesión técnica. |
| **Código Ubigeo** | Campo de texto | Solo lectura | `040201` | ✅ Confirmado en sesión técnica. |
| **Tipo de zona** | Campo de texto | Solo lectura | `URBANA` | ✅ Confirmado en sesión técnica. |
| **M.S.N.M** | Campo numérico entero | Solo lectura | `15` | ✅ Confirmado en sesión técnica. |
| **Alrededor centro penitenciario?** | Toggle / Switch (deshabilitado) | Solo lectura | `No` (Inactivo) | ✅ Confirmado en sesión técnica. |
| **Google Maps (Ver coordenadas)** | Enlace / Link externo | Solo lectura | `https://maps.google.com/?q=-16.425120,-73.104580` | ✅ Enlace externo de consulta geográfica. |

---

#### B. Pestaña 'Torre' (Soporte Estructural)

| Campo / Control | Tipo de Control | Modo | Valor de Referencia | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Ubicación de torre** | Campo de texto | Solo lectura | `OUTDOOR` | ✅ Confirmado en sesión técnica. |
| **Clasificación de torre** | Campo de texto | Solo lectura | `ROOFTOP` | ✅ Confirmado en sesión técnica. |
| **Tipo de torre** | Campo de texto | Solo lectura | `Autosoportada` | ✅ Confirmado en sesión técnica. |
| **Altura de torre (m)** | Campo numérico | Solo lectura | `30.00` | ✅ Confirmado en sesión técnica. |
| **Altura de edificio (m)** | Campo numérico | Solo lectura | `0.00` | ✅ Confirmado en sesión técnica. |
| **Tipo de Mimetizado** | Campo de texto | Solo lectura | `No Aplica` | ✅ Confirmado en sesión técnica. |
| **Mimetizado** | Campo de texto | Solo lectura | `No` | ✅ Confirmado en sesión técnica. |

> [!NOTE]
> **Campos de torre retirados / no visualizados en la interfaz actual:**
> Los siguientes campos estaban definidos en la matriz original, pero han sido eliminados o no se visualizan en la interfaz actual:
> - `Titularidad / Propiedad`
> - `Instalador de la Torre`
> - `Torrero Responsable`
> - `Fecha Instalación Torre`

---

#### C. Pestaña 'Propietario'

##### C.1 Pestaña 'Propietario' / Términos Contractuales

| Campo / Control | Tipo de Control | Modo | Valor de Referencia | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Instalación en Vía Pública** | Casilla de verificación (deshabilitada) | Solo lectura | `Desmarcado` (No) | ✅ Catálogo del sistema: `Si` / `No`. |
| **Instalación Equipos por Torrero** | Casilla de verificación (deshabilitada) | Solo lectura | `Marcado` (Sí) | ✅ Confirmado en sesión técnica. |
| **Tipo de Gerencia** | Campo de texto | Solo lectura | `B2B` | ✅ Confirmado en sesión técnica. |

##### C.2 Pestaña 'Propietario' / Infraestructura

| Campo / Control | Tipo de Control | Modo | Valor de Referencia | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Indicativo Renta** | Campo de texto | Solo lectura | `Con renta` | ✅ Catálogo del sistema: `Con renta`, `Sin renta`. |
| **Razón Social de la Empresa** | Campo de texto | Solo lectura | `TELEFONICA DEL PERU S.A.A.` | ✅ Catálogo oficial de adquisiciones (30 razones sociales). Abreviatura: `TDP`. |
| **Tipo de Adquisición** | Campo de texto | Solo lectura | `Torrero` | ✅ Catálogo del sistema: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. |
| **Tipo plazo** | Campo de texto | Solo lectura | `Plazo forzoso` | ✅ Catálogo del sistema (Disolución contractual): `Plazo forzoso`, `Plazo no forzoso`, `Plazo forzoso (con penalidad)`, `Plazo no forzoso (con penalidad)`. |
| **Plazo del Contrato** | Campo de texto | Solo lectura | `10 años` | ✅ Confirmado en sesión técnica. |
| **Límite de días** | Campo de texto | Solo lectura | `30` | ✅ Confirmado en sesión técnica. |
| **Fecha inicio contrato** | Campo de fecha | Solo lectura | `01/01/2020` | ✅ Confirmado en sesión técnica. |
| **Fecha fin contrato** | Campo de fecha | Solo lectura | `31/12/2029` | ✅ Confirmado en sesión técnica. |

##### C.3 Pestaña 'Propietario' / Piso

| Campo / Control | Tipo de Control | Modo | Valor de Referencia | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Indicativo Renta** | Campo de texto | Solo lectura | `Con renta` | ✅ Catálogo del sistema: `Con renta`, `Sin renta`. |
| **Razón Social de la Empresa** | Campo de texto | Solo lectura | `TORRES UNIDAS DEL PERU S.R.L.` | ✅ Catálogo oficial de adquisiciones (Abrev: `TORRES UNIDAS`) / Clasificación tercero: `Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad`. |
| **Tipo de Adquisición** | Campo de texto | Solo lectura | `Tercero` | ✅ Catálogo del sistema: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. |
| **Tipo plazo** | Campo de texto | Solo lectura | `Plazo forzoso` | ✅ Catálogo del sistema (Disolución contractual): `Plazo forzoso`, `Plazo no forzoso`, `Plazo forzoso (con penalidad)`, `Plazo no forzoso (con penalidad)`. |
| **Plazo del Contrato** | Campo de texto | Solo lectura | `5 años` | ✅ Confirmado en sesión técnica. |
| **Límite de días** | Campo de texto | Solo lectura | `30` | ✅ Confirmado en sesión técnica. |
| **Fecha inicio contrato** | Campo de fecha | Solo lectura | `15/02/2020` | ✅ Confirmado en sesión técnica. |
| **Fecha fin contrato** | Campo de fecha | Solo lectura | `14/02/2025` | ✅ Confirmado en sesión técnica. |

##### C.4 Pestaña 'Propietario' / Servidumbre de Paso

| Campo / Control | Tipo de Control | Modo | Valor de Referencia | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Adquisición** | Campo de texto | Solo lectura | `Tercero` | ✅ Catálogo del sistema: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. |
| **Tipo plazo** | Campo de texto | Solo lectura | `Plazo no forzoso` | ✅ Catálogo del sistema (Disolución contractual): `Plazo forzoso`, `Plazo no forzoso`, `Plazo forzoso (con penalidad)`, `Plazo no forzoso (con penalidad)`. |
| **Límite de días** | Campo de texto | Solo lectura | `-` | ✅ Confirmado en sesión técnica. |
| **Fecha inicio contrato** | Campo de fecha | Solo lectura | `01/03/2020` | ✅ Confirmado en sesión técnica. |
| **Fecha fin contrato** | Campo de fecha | Solo lectura | `-` | ✅ Confirmado en sesión técnica. |

##### C.5 Pestaña 'Propietario' / Suministro Eléctrico

| Campo / Control | Tipo de Control | Modo | Valor de Referencia | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Adquisición** | Campo de texto | Solo lectura | `Propio` | ✅ Catálogo del sistema: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. |
| **Razón Social de la Empresa** | Campo de texto | Solo lectura | `TELEFONICA DEL PERU S.A.A.` | ✅ Catálogo oficial de adquisiciones (`TDP`). |
| **Empresa suministro electrico** | Campo de texto | Solo lectura | `SOCIEDAD ELÉCTRICA DEL SUR OESTE S.A.` | ✅ Empresa concesionaria eléctrica regional (SEAL). |
| **N° de Suministro** | Campo de texto | Solo lectura | `SUM-8834912` | ✅ Confirmado en sesión técnica. |
| **Tarifa S.E.** | Campo de texto | Solo lectura | `BT5B` | ✅ Catálogo oficial de tarifas: `BT5B`, `BT5`, `BT4`, `MT4`, `MT3`, `BT3`, `MT2`, `BT2`, `CL`, `BT5D`, `BT5A`. |
| **Local S.E.** | Campo de texto | Solo lectura | `SUB-ESTACIÓN OCOÑA` | ✅ Confirmado en sesión técnica. |
| **Potencia Contratada** | Campo de texto | Solo lectura | `15.00 kW` | ✅ Confirmado en sesión técnica. |

##### C.6 Pestaña 'Propietario' / Espacio Adicional

| Campo / Control | Tipo de Control | Modo | Valor de Referencia | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Indicativo renta** | Campo de texto | Solo lectura | `Con renta` | ✅ Catálogo del sistema: `Con renta`, `Sin renta`. |
| **Tipo Moneda** | Campo de texto | Solo lectura | `PEN (S/)` | ✅ Confirmado en sesión técnica. |
| **Monto** | Campo de texto | Solo lectura | `1,500.00` | ✅ Confirmado en sesión técnica. |
| **Fecha inicio Contrato** | Campo de fecha | Solo lectura | `01/06/2020` | ✅ Confirmado en sesión técnica. |
| **Fecha Fin Contrato** | Campo de fecha | Solo lectura | `31/05/2025` | ✅ Confirmado en sesión técnica. |
| **Tipo Plazo** | Campo de texto | Solo lectura | `Plazo forzoso` | ✅ Catálogo del sistema (Disolución contractual): `Plazo forzoso`, `Plazo no forzoso`, `Plazo forzoso (con penalidad)`, `Plazo no forzoso (con penalidad)`. |

---

##### C.7 Catálogo Maestro del Sistema — Módulo Propietarios (Sites Inventory)

> Fuente oficial: [`02_contexto/sites_inventory/catalogo_selectores_formulario_codigos_unicos.md`](../../02_contexto/sites_inventory/catalogo_selectores_formulario_codigos_unicos.md)

| Dimensión / Atributo | Valores Catalogados en el Sistema |
| :--- | :--- |
| **Disolución Contractual / Tipo Plazo** | `Plazo forzoso`, `Plazo no forzoso`, `Plazo forzoso (con penalidad)`, `Plazo no forzoso (con penalidad)` |
| **Indicativo Renta** | `Con renta`, `Sin renta` |
| **Tipo Adquisición** | `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador` |
| **Clasificación Tercero** | `Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad` |
| **Instalación en Vía Pública** | `Si`, `No` |
| **Tarifa S.E.** | `BT5B`, `BT5`, `BT4`, `MT4`, `MT3`, `BT3`, `MT2`, `BT2`, `CL`, `BT5D`, `BT5A` |
| **Razones Sociales Oficiales (Adquisiciones)** | `CONTINENTAL TOWERS PERU S.A.` (`CONTINENTAL TOWERS`), `TORRES UNIDAS DEL PERU S.R.L.` (`TORRES UNIDAS`), `INVERSIONES BALESIA S.A.C` (`BALESIA`), `TORRES ANDINAS S.A.` (`TORRES ANDINAS`), `ATC SITIOS DEL PERU S.R.L` (`ATC`), `TELXIUS TORRES PERU S.A.C` (`TELXIUS`), `AWC PERU S.A.C` (`AWC`), `PHOENIX TOWER INTERNATIONAL PERU S.A.C.` (`PHOENIX`), `SBA TORRES PERU S.A.C.` (`SBA`), `BTS TOWERS DEL PERÚ S.A.C` (`BTS TOWERS`), `TELECOMMUNICATIONS PARTNERS S.A.C.` (`TEL. PARTNERS`), `DESARROLLO DE INFRAESTRUCTURA DE TELECOMUNICACIONES PERU S.A.C.` (`INFRATEL`), `DESARROLLOS TERRESTRES PERU S.A.` (`DESARROLLOS TERRESTRE`), `TELECOM BUSINESS SOLUTION S.R.L.` (`TBS`), `TORRECOM PERU S.R.L` (`TORRECOM`), `INFRATEL TOWERS S.A.C.` (`INFRATEL TOWERS`), `ANDEAN TELECOM PARTNER` (`ATP`), `QMC TELECOM PERU S.A.C` (`QMC`), `LAP INMOBILIARIA S.R.L` (`LAP`), `ICON TOWER PERU S.R.L.` (`ICON TOWER`), `ENTEL PERU S.A.` (`ENTEL`), `AMERICA MOVIL PERU S.A.C.` (`CLARO`), `VIETTEL PERU S.A.C.` (`BITEL`), `MAYU TELECOMUNICACIONES SOCIEDAD ANONIMA CERRADA` (`MAYUTEL`), `FONDO DE INVERSION EN TELECOMUNICACIONES - FITEL` (`FITEL`), `IPT PERU S.A.C.` (`IPT`), `ANDESAT PERU S.A.C.` (`ANDESAT PERU`), `PROGRAMA NACIONAL DE TELECOMUNICACIONES - PRONATEL` (`PRONATEL`), `TELEFONICA DEL PERU S.A.A.` (`TDP`), `AP WIRELESS PERU SERVICES S.R.L.` (`Ap Wireless`) |

---

#### D. Pestaña 'Actividades' (Registro de Actividades y Sección Documental)

> 📌 **Comportamiento As-Is Verificado (Evidencia `HU-SIT-002-ref05`):**  
> En el sistema Legacy no existe una grilla interactiva ni visualización tabular de datos para las actividades. La pestaña se compone de dos fieldsets/contenedores visuales:  
> 1. **Registro de actividades:** Área informativa de solo lectura sin estructura de columnas, que al no contar con registros asociados despliega el texto estático `"Sin datos registrados."` (`MSG-SIT-INF-003`).  
> 2. **Documentos:** Contenedor documental protegido por control de acceso RBAC. En ausencia del permiso requerido (`Ver Documentos`), la interfaz bloquea el contenido y despliega el mensaje `"Usted no tiene permisos para ver esta sección"`.

| Componente / Bloque | Tipo de Control | Modo | Comportamiento en Pantalla | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Fieldset 'Registro de actividades'** | Contenedor / Card informativa | Solo lectura | Despliega el estado de las actividades registradas sobre el código único. En el sistema legacy no cuenta con grilla de columnas. | ✅ Verificado en evidencia As-Is (`HU-SIT-002-ref05`). |
| **Estado Vacío de Actividades** | Texto / Etiqueta informativa | Solo lectura | Muestra el mensaje literal `"Sin datos registrados."` (`MSG-SIT-INF-003`) cuando no existen intervenciones históricas vinculadas. | ✅ Confirmado en sesión técnica y captura. |
| **Fieldset 'Documentos'** | Contenedor de visualización documental | Condicionado (RBAC) | Sección destinada a la visualización de los expedientes/documentos asociados al sitio (integrada conceptualmente con `ms-document-manager`). | ✅ Verificado en evidencia As-Is (`HU-SIT-002-ref05`). |
| **Mensaje de Restricción Documental** | Mensaje de advertencia / Seguridad | Solo lectura | Si el usuario no cuenta con el permiso `Ver Documentos` ([`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md)), la sección despliega `"Usted no tiene permisos para ver esta sección"`. | ✅ Confirmado en sesión técnica y captura. |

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

| Código SSOT | Nombre Oficial de la Regla | Condición Funcional en esta HU | Estado / Definición |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Permisos de Acceso, Segregación y Confidencialidad por Empresa** | Visualización integral en modo solo lectura gobernada por el permiso `Visualizar Codigo Unico`. La segregación por pertenencia de empresa aplica a nivel de listado de sitios. En la pestaña 'Actividades', la subsección 'Documentos' evalúa la capacidad complementaria `Ver Documentos`. | ✅ [Dato Entregado / Resuelto]: La matriz de perfiles y capacidades RBAC se encuentra en [`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md). Para esta historia de consulta (solo lectura), todos los roles autorizados con `Visualizar Codigo Unico` acceden a las 4 pestañas; dentro de la pestaña 'Actividades', el bloque 'Documentos' se condiciona al permiso `Ver Documentos`. |
| **`RN-SIT-009`** | **Validación de Existencia de Código Único en Consulta** | Si no existe se muestra mensaje. | ✅ Validado. Homologado formalmente a `RN-SIT-009` para evitar colisiones en glosario. |
| **`RN-SIT-010`** | **Navegación Reactiva y Persistencia de Contexto por Pestañas** | Navegación sin recargar la página completa (SPA/Microfrontend), manteniendo en memoria el contexto del sitio consultado. | ✅ Validado. Homologado formalmente a `RN-SIT-010`. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Alineado con el catálogo oficial `01_glosario/dominios/sites_inventory.md`)*

- **Mensaje de Carga / Spinner:** `MSG-SIT-INF-004`  
  *Contexto:* Indicador visual reactivo desplegado mientras el microservicio backend responde la trama técnica del sitio.

- **Mensaje de Error (Sitio inexistente):** `MSG-SIT-ERR-004`  
  *Contexto:* Desplegado cuando el parámetro de ruta en la URL no corresponde a ningún sitio válido en la base de datos.

- **Mensaje Informativo (Sin actividades registradas):** `MSG-SIT-INF-003`  
  *Contexto:* Desplegado en el contenedor "Registro de actividades" cuando el sitio no cuenta con intervenciones históricas registradas (texto As-Is: `"Sin datos registrados."`).

- **Mensaje de Restricción de Acceso Documental:** `MSG-SIT-WRN-001`  
  *Contexto:* Desplegado en el contenedor "Documentos" cuando el usuario carece del permiso `Ver Documentos` (texto As-Is: `"Usted no tiene permisos para ver esta sección"`).

- **Mensaje de Error General de Recuperación:** `MSG-SIT-ERR-002`  
  *Contexto:* Fallo de comunicación o indisponibilidad del servicio de inventario.

- ⚠️ **Mensajes pendientes de definición funcional:**  
  - *Definir si se presentará un mensaje de confirmación al presionar "Volver al listado" o si la redirección es directa e inmediata.*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Grilla de Códigos Únicos con Menú Contextual Abierto sobre Fila 8 ("Ver Detalle")
* **Archivo local:** [`assets/HU-SIT-002-ref01-grilla-accion-ver-detalle.png`](assets/HU-SIT-002-ref01-grilla-accion-ver-detalle.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en evidencia técnica):**  
  Muestra la grilla general de Códigos Únicos en `/uniquecodes/#!`. En la fila 1 (sitio `TU00112`), se observa el menú contextual desplegado con la opción activa "Ver Detalle", que constituye el punto de entrada a este requerimiento.

### Referencia Visual 02: Vista de Información Básica (Fieldsets 1, 2, 3 y 4)
* **Archivo local:** [`assets/HU-SIT-002-ref02-detalle-informacion-basica.png`](assets/HU-SIT-002-ref02-detalle-informacion-basica.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en evidencia técnica):**  
  Vista principal del sitio en `/uniquecodes/TU00112` con la pestaña "Resumen" activa por defecto, conteniendo campos como ubicación departamental/provincial/distrital, coordenadas geográficas y fechas operativas en modo solo lectura.

### Referencia Visual 03: Vista de Pestaña "Torre"
* **Archivo local:** [`assets/HU-SIT-002-ref03-detalle-tab-torre.png`](assets/HU-SIT-002-ref03-detalle-tab-torre.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en evidencia técnica):**  
  Pestaña "Torre" desplegada, mostrando los campos como ubicacion de torre, altura de torre, tipo mimetizado, mimetizado.

### Referencia Visual 04: Vista de Pestaña "Propietario"
* **Archivo local:** [`assets/HU-SIT-002-ref04-detalle-tab-propietario.png`](assets/HU-SIT-002-ref04-detalle-tab-propietario.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en evidencia técnica):**  
  Pestaña "Propietario" detallando los términos contractuales, condiciones de infraestructura, piso, servidumbre de paso, suministro eléctrico y espacio adicional.

### Referencia Visual 05: Vista de Pestaña "Actividades"
* **Archivo local:** [`assets/HU-SIT-002-ref05-detalle-tab-actividades.png`](assets/HU-SIT-002-ref05-detalle-tab-actividades.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Verificado en evidencia técnica):**  
  Pestaña "Actividades" correspondiente al sitio `LI07237 CALLE_OCONOR`. Se comprueba que en el sistema actual no existe una grilla de datos: el bloque "Registro de actividades" muestra el mensaje "Sin datos registrados." y el bloque inferior "Documentos" presenta la restricción "Usted no tiene permisos para ver esta sección".

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Ficha de Detalle):** `https://siteinventory.plandeobras.com/uniquecodes/TU00112`  
- **URL Origen (Grilla General):** `https://siteinventory.plandeobras.com/uniquecodes/#!`  
- **Módulo Legacy:** Sites Inventory / HUBLEAN — codigos unicos  
- **Código de Sitio Utilizado en Prueba:** `TU00112` (Fila 8 de grilla general)  
- **Catálogo de Roles y Permisos:** [`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md)  
- **Jira / Ticket Origen:** `⚠️ REQ-SIT-002 / JIRA-PENDIENTE` *(Por precisar por el Product Owner)*  
- **Figma / UX To-Be:** `⚠️ Pendiente de entrega por equipo de UX`  
- **Trazabilidad Funcional:** Vinculado al dominio `sites_inventory`, dependiente de la grilla de consulta base `HU-SIT-001`.
