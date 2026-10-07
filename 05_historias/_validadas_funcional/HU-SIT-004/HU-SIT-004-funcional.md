---
id: HU-SIT-004
title: "Especificación Funcional: Edición y Actualización de Atributos de Código Único"
domain: sites_inventory
bounded_context: sites_inventory
applicable_business_rules:
  - RN-SIT-006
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
  - RN-SIT-027
  - RN-SIT-028
  - RN-SIT-029
  - RN-SIT-030
  - RN-SIT-031
  - RN-GLO-002
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-004 -- Especificación Funcional: Edición y Actualización de Atributos de Código Único

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Módulo:** Códigos Únicos y Detalle de Log (`/uniquecodes` y `/uniquecodes/logdetails/{codigo}`)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se sincroniza y homologa formalmente la taxonomía del rol de usuario en la declaración funcional acorde a los roles operativos del sistema (`Administrador`, `Operaciones`, `Contratos`, `Regulatorio`, `Reubicador`, `Desmontador`, `Planning`) y la capacidad habilitante `"Editar Codigo Unico"` según `RN-SIT-027`. Resto de secciones preservadas íntegramente.  

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Solución funcional, matriz RBAC y navegación por pestañas](#22-solución-funcional-matriz-rbac-y-navegación-por-pestañas)
  - [2.3 Delimitación estricta de alcance](#23-delimitación-estricta-de-alcance)
- [3. Matriz de Reglas de Negocio y Validaciones](#3-matriz-de-reglas-de-negocio-y-validaciones)
- [4. Flujo Operativo y Proceso End-to-End](#4-flujo-operativo-y-proceso-end-to-end)
- [5. Prototipos y Estados Visuales (To-Be)](#5-prototipos-y-estados-visuales-to-be)
- [6. Posibles Escenarios Operativos](#6-posibles-escenarios-operativos)
- [7. Criterios de Aceptación (Gherkin BDD para QA)](#7-criterios-de-aceptación-gherkin-bdd-para-qa)
- [8. Evidencias Visuales y Referencias As-Is](#8-evidencias-visuales-y-referencias-as-is)
- [9. Dependencias Funcionales](#9-dependencias-funcionales)
- [10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)](#10-quality-gates-y-criterios-de-listo-dor--dod-funcional)

---

## 1. Declaración de la Historia

**Como** Usuario autenticado con rol `Administrador`, `Operaciones`, `Contratos`, `Regulatorio`, `Reubicador`, `Desmontador` o `Planning` que cuente con la capacidad oficial `"Editar Codigo Unico"` y permisos granulares de edición por sección según la asignación de perfil del sistema  
**Quiero** Modificar los atributos técnicos, físicos, de ubicación territorial, situación operativa y componentes patrimoniales de un sitio existente mediante un formulario modal interactivo protegido por permisos granulares por sección/campo  
**Para** Mantener sincronizada la ficha técnica del sitio ante adendas contractuales, replanteos de ingeniería o ceses de operación (bajas), garantizando la integridad de los datos mediante gobernanza RBAC y una bitácora transaccional inmutable de auditoría para prevenir alteraciones no autorizadas y sustentar fiscalizaciones operativas.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
En el ciclo de vida de la infraestructura de telecomunicaciones, los sitios registrados sufren modificaciones físicas periódicas, adendas en los contratos de arrendamiento de predios, reemplazos de tecnología o soporte estructural, renegociaciones energéticas y, eventualmente, ceses operativos definitivos (bajas de sitio). 

Permitir la actualización directa sobre el registro existente es indispensable para no duplicar estaciones ni romper la trazabilidad histórica de obras y proyectos asociados (Itemplans). No obstante, dado el impacto que un cambio de estado, nombre o ubicación acarrea sobre la cobertura y los compromisos regulatorios ante el MTC, el proceso de edición exige un control granular de permisos (RBAC) por sección y campo sensible, asegurando que cada rol solo pueda alterar los atributos para los cuales está facultado, dejando una bitácora inmutable de auditoría de cada modificación.

### 2.2 Solución funcional, matriz RBAC y navegación por pestañas
El usuario autorizado localiza el sitio en la grilla de Códigos Únicos (`HU-SIT-001`), despliega el menú contextual de acciones de fila (`⋮`) y selecciona la opción **"Editar Código"** (habilitada exclusivamente si cuenta con el permiso `Editar código único`).

#### Matriz de Permisos Granulares de Edición (RBAC)
El formulario modal evalúa en tiempo real los permisos del usuario para habilitar o restringir cada sección o campo sensible (`RN-SIT-027`):

| Nivel / Sección | Campo o Bloque | Permiso Requerido | Comportamiento sin el Permiso |
| :--- | :--- | :--- | :--- |
| **Menú de Fila** | Opción *"Editar Código"* | `Editar código único` | La opción no se visualiza en el menú contextual de la fila. |
| **Campos Generales** | Situación sitio, fechas (tráfico), medio Tx, contratos, tipo estación | `Editar código único` | Habilitados para edición según el estado operativo del sitio. |
| **Campo Sensible** | **Fecha de baja de sitio** | `Edit fecha baja sitio` | Modo **Solo Lectura**. Permanece bloqueado para edición. |
| **Pestaña / Bloque** | **Pestaña Ubicación** (Dirección, Coordenadas, Cascada Territorial) | `Editar leyenda de ubicación` | Toda la sección Ubicación se visualiza en modo **Solo Lectura** (deshabilitada). |
| **Pestaña / Bloque** | **Pestaña Torre** (Tipo, alturas, fabricante, mimetizado) | `Editar leyenda de torre` | Toda la pestaña Torre se visualiza en modo **Solo Lectura** (deshabilitada). |
| **Campo Sensible** | **Nombre de estación** | `Editar nombre de estación` | Modo **Solo Lectura**. Bloqueado para edición (sin botón para generar nombres). |

#### Campos Estrictamente No Editables (Inmutables)
Independientemente de los permisos del usuario, los siguientes campos son siempre de solo lectura en edición:
1. **Código Único:** Identificador oficial inmutable asignado en la creación (llave de inventario).
2. **Código Ubigeo:** Código INEI de 10 dígitos autocalculado territorialmente (`RN-SIT-015`).
3. **Tipo de Zona:** Categoría territorial autocalculada (`URBANA`/`RURAL`).
4. **Badge Tráfico Móvil:** Indicador visual calculado según la vigencia de tráfico (`RN-SIT-029`).

#### Comportamiento Reactivo Clave
1. **Regla de Baja de Sitio y Cierre Operativo (`RN-SIT-028`):**
   - Requiere el permiso `Edit fecha baja sitio`.
   - Si se ingresa una fecha válida en `Fecha de baja de sitio`:
     - El switch `Estado Global` conmuta automáticamente a **`Inactivo`**.
     - El switch `Operatividad Global` conmuta automáticamente a **`Inoperativo`**.
     - Ambos switches se bloquean y quedan deshabilitados para edición manual.
   - Si el usuario borra la `Fecha de baja de sitio`, ambos switches se desbloquean y vuelven a ser editables manualmente.
2. **Regla de Vigencia de Tráfico Móvil (`RN-SIT-029`):**
   - Al modificar la `Fecha última de tráfico registrado`, se calcula la antigüedad respecto a la fecha actual:
     - Antigüedad $\le 90\text{ días}$ (3 meses): Badge verde "Con tráfico".
     - Antigüedad $> 90\text{ días}$ o fecha vacía: Badge gris/alerta "Sin tráfico".
   - El cambio visual del badge se consolida al guardar el formulario.
3. **Modal de Confirmación de Guardado (`RN-SIT-030`):**
   - Al pulsar "GUARDAR", tras la validación transversal (`RN-SIT-018`) y persistencia exitosa, se despliega una ventana modal informativa emergente con el mensaje: *"Los datos han sido guardados satisfactoriamente."* (`MSG-SIT-SUC-002`). Al presionar "Aceptar", se cierra el diálogo y la grilla se refresca mostrando los valores actualizados.
4. **Auditoría Transaccional Inmutable (`RN-SIT-031`):**
   - Todo cambio persiste un registro en la bitácora de auditoría detallando usuario, fecha/hora y comparativa de valores anteriores vs. valores nuevos.
   - La información queda disponible en la vista `/uniquecodes/logdetails/{codigo}` accesible mediante la acción "Ver Log de Código" de la grilla.

### 2.3 Delimitación estricta de alcance
- **Incluido:** Edición de atributos de sitios existentes, control RBAC por sección y campo, reactividad de baja y tráfico, modal de confirmación, refresco de grilla y pantalla de detalle de log.
- **Excluido:** Creación inicial de Código Único (`HU-SIT-003`), eliminación física de registros (prohibida por gobernanza), publicación de eventos asíncronos en Kafka hacia sistemas externos (SAP PM, Remedy) y gestión de expedientes documentales de B&S.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código de Regla | Nombre Canónico | Tipo | Comportamiento Funcional Esperado |
| :--- | :--- | :---: | :--- |
| **`RN-SIT-027`** | Permisos de Edición Granular | Seguridad RBAC | Evalúa los 5 permisos: `Editar código único`, `Edit fecha baja sitio`, `Editar leyenda de ubicación`, `Editar leyenda de torre` y `Editar nombre de estación`. Deshabilita controles no autorizados. |
| **`RN-SIT-028`** | Baja de Sitio y Cierre Operativo Reactivo | Lógica de Transición | Al ingresar Fecha de Baja, fuerza Estado a Inactivo y Operatividad a Inoperativo bloqueando ambos switches. Al vaciar la fecha, desbloquea ambos switches. |
| **`RN-SIT-029`** | Vigencia de Tráfico Móvil y Badge Dinámico | Lógica de Cálculo | Evalúa ventana de 90 días sobre fecha de tráfico. $\le 90\text{ días}$: Verde ("Con tráfico"); $> 90\text{ días}$ o vacía: Gris/Alerta ("Sin tráfico"). Se consolida al guardar. |
| **`RN-SIT-030`** | Modal de Guardado Satisfactorio | Notificación UI | Muestra ventana modal emergente con `MSG-SIT-SUC-002` tras la persistencia exitosa antes de refrescar la grilla. |
| **`RN-SIT-031`** | Auditoría Transaccional Obligatoria | Auditoría / Integridad | Registra atómicamente en bitácora el par (campo, valor_anterior, valor_nuevo), usuario y timestamp. Falla en log ejecuta rollback con `MSG-SIT-ERR-013`. |
| **`RN-SIT-006`** | Identificación Unívoca de Nombre de Estación | Validación | Si se altera Nombre de Estación, se valida que no colisione con otro sitio existente (`MSG-SIT-ERR-007`). |
| **`RN-SIT-013`** | Formato Decimal de Coordenadas Geográficas | Validación | Valida formato decimal con punto en Latitud y Longitud si se edita ubicación (`MSG-SIT-ERR-006`). |
| **`RN-SIT-014`** | Cascada Jerárquica Geográfica | Formulario | Cascada Departamento $\rightarrow$ Provincia $\rightarrow$ Distrito $\rightarrow$ Centro Poblado al editar territorio. |
| **`RN-SIT-015`** | Autocálculo Territorial de Ubigeo y Zona | Integridad | Autocálculo inmutable de Ubigeo (10 dígitos) y Zona al elegir Centro Poblado. Bloqueados para edición. |
| **`RN-SIT-016`** | Dependencia de Mimetizado de Torre | Cascada | Opciones de mimetizado secundario dependen de `Mimetizado tipo`. |
| **`RN-SIT-017`** | Clasificación Obligatoria de Terceros | Reactividad | Exige `Clasificación tercero` si `Tipo de Adquisición = Tercero` en componentes de propietario. |
| **`RN-SIT-018`** | Validación Integral Multi-pestaña al Guardar | Bloqueante | Valida campos mandatorios en todas las secciones habilitadas al pulsar GUARDAR (`MSG-SIT-ERR-005`). |
| **`RN-SIT-020`** | Reactividad por Requerimiento de Alta | Lógica de Estado | Controla obligatoriedad de fecha P.E.S. en 'Finalizado implementación' (`MSG-SIT-ERR-008`). |
| **`RN-SIT-024`** | Condicionalidad de Estación Móvil por Tipo | Reactividad | Sección móvil aplica únicamente a tipos `EB`/`EBC` y `HBTS`. En fijos/pasivos se desactiva y limpia. |
| **`RN-SIT-025`** | Reactividad Torre según Ubicación | Reactividad | Si Ubicación es `INDOOR`, deshabilita Clasificación y Tipo de torre; si es `OUTDOOR`, los exige. |
| **`RN-SIT-026`** | Obligatoriedad Altura de Edificio | Reactividad | Altura de edificio obligatoria solo si clasificación es `ROOFTOP` o `MOVIL`. Deshabilitada en `GREENFIELD`. |
| **`RN-GLO-002`** | Seguridad y Autenticación en Capa de Sesión | Seguridad | Petición respaldada por token JWT Bearer vigente con claims autorizados. |

### Catálogo Oficial de Mensajes de la Historia

| Código | Tipo | Mensaje Oficial | Disparador Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-SUC-002`** | Éxito | `Los datos han sido guardados satisfactoriamente.` | Modal informativo emergente tras completar el guardado transaccional y bitácora. |
| **`MSG-SIT-ERR-005`** | Error | `Existen campos obligatorios pendientes de completar. Por favor revise las pestañas del formulario.` | Banner superior cuando hay campos mandatorios vacíos en las secciones editadas. |
| **`MSG-SIT-ERR-006`** | Error | `El formato de coordenadas es inválido. Use formato decimal con punto (.) ej. -12.345678.` | Detección de comas o letras en coordenadas de latitud/longitud. |
| **`MSG-SIT-ERR-007`** | Error | `El nombre de estación o código único ya se encuentra registrado en el inventario.` | Colisión al modificar el nombre de estación por uno existente. |
| **`MSG-SIT-ERR-009`** | Error | `No cuenta con los permisos requeridos para modificar este campo o sección del sitio.` | Intento de alteración de campos o secciones restringidas por el esquema RBAC. |
| **`MSG-SIT-ERR-013`** | Error | `No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario.` | Error en el almacenamiento de la bitácora de auditoría transaccional. |
| **`MSG-SIT-CNF-001`** | Confirmación | `¿Está seguro de que desea salir? Se perderán los datos no guardados en el formulario.` | Al presionar CANCELAR o cruz de cierre habiendo datos editados. |

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Grilla de Códigos Únicos"]) --> SeleccionaFila["Localiza sitio en la grilla y despliega menú contextual '⋮'"]
    SeleccionaFila --> ValidaPermisoEdit{"¿Posee permiso<br>'Editar código único'?"}
    
    ValidaPermisoEdit -- "No" --> SinOpcionEdit["Opción 'Editar Código' no se renderiza en el menú"]
    SinOpcionEdit --> FinSinAcceso(["🔴 Fin"])
    
    ValidaPermisoEdit -- "Sí" --> ClicEditar["Usuario hace clic en 'Editar Código'"]
    ClicEditar --> CargaDatos["Sistema abre Modal de Edición y precarga datos vigentes del sitio"]
    
    CargaDatos --> EvaluaRBAC["Sistema evalúa permisos granulares en tiempo real:"]
    EvaluaRBAC --> EvalBaja{"¿Tiene 'Edit fecha baja sitio'?"}
    EvalBaja -- "No" --> BajaReadOnly["Fecha de Baja en Solo Lectura"]
    EvalBaja -- "Sí" --> BajaEditable["Fecha de Baja editable"]
    
    EvaluaRBAC --> EvalUbicacion{"¿Tiene 'Editar leyenda de ubicación'?"}
    EvalUbicacion -- "No" --> UbicacionReadOnly["Pestaña Ubicación en Solo Lectura"]
    EvalUbicacion -- "Sí" --> UbicacionEditable["Pestaña Ubicación editable"]
    
    EvaluaRBAC --> EvalTorre{"¿Tiene 'Editar leyenda de torre'?"}
    EvalTorre -- "No" --> TorreReadOnly["Pestaña Torre en Solo Lectura"]
    EvalTorre -- "Sí" --> TorreEditable["Pestaña Torre editable"]
    
    EvaluaRBAC --> EvalNombre{"¿Tiene 'Editar nombre de estación'?"}
    EvalNombre -- "No" --> NombreReadOnly["Nombre de Estación en Solo Lectura"]
    EvalNombre -- "Sí" --> NombreEditable["Nombre de Estación editable"]
    
    BajaEditable --> ModificaBaja{"¿Ingresa Fecha de Baja?"}
    ModificaBaja -- "Sí" --> FuerzaInactivo["Estado pasa a 'Inactivo' y Operatividad a 'Inoperativo' (switches bloqueados)"]
    ModificaBaja -- "No / Se borra" --> SwitchesHabilitados["Switches Estado y Operatividad habilitados para edición manual"]
    
    FuerzaInactivo --> ModificaTrafico["Usuario actualiza Fecha de Tráfico"]
    SwitchesHabilitados --> ModificaTrafico
    BajaReadOnly --> ModificaTrafico
    
    ModificaTrafico --> ClicGuardar["Usuario pulsa botón 'GUARDAR'"]
    ClicGuardar --> ValidaIntegral{"¿Campos mandatorios válidos en secciones editadas?"}
    
    ValidaIntegral -- "No" --> BannerError["Bloquea guardado, emite MSG-SIT-ERR-005 y resalta controles en rojo"]
    BannerError --> CargaDatos
    
    ValidaIntegral -- "Sí" --> ValidaUnicidadNombre{"¿Se modificó nombre y colisiona?"}
    ValidaUnicidadNombre -- "Sí" --> ErrorNombre["Retorna MSG-SIT-ERR-007: Nombre de estación ya registrado"]
    ErrorNombre --> CargaDatos
    
    ValidaUnicidadNombre -- "No" --> PersisteTransaccion["Backend ejecuta transacción atómica: actualiza sitio e inserta bitácora"]
    PersisteTransaccion --> FallaLog{"¿Falla la inserción de auditoría?"}
    
    FallaLog -- "Sí" --> Rollback["Ejecuta ROLLBACK y emite MSG-SIT-ERR-013"]
    Rollback --> CargaDatos
    
    FallaLog -- "No" --> ModalExito["Despliega Modal Informativo MSG-SIT-SUC-002: 'Los datos han sido guardados satisfactoriamente.'"]
    ModalExito --> ClicAceptar["Usuario pulsa 'Aceptar'"]
    ClicAceptar --> CierraModal["Cierra modal y refresca la fila en la grilla principal"]
    CierraModal --> FinExito(["🟢 Fin: Sitio Actualizado y Auditado"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

### 5.1 Menú Contextual de Fila en Grilla
- Menú emergente de tres puntos (`⋮`):
  - **Editar Código:** Visible si cuenta con `Editar código único`. Abre el modal de edición.
  - **Ver Detalle:** Abre la ficha de consulta en modo solo lectura (`HU-SIT-002`).
  - **Ver Log de Código:** Navega a la pantalla de trazabilidad `/uniquecodes/logdetails/{codigo}`.

### 5.2 Formulario Modal de Edición
- **Cabecera del Modal:**
  - Título: `Editar Código Único: PI00901`.
  - Badge visual de Código Único (bloqueado para edición).
  - Cruz de cierre `✖` a la derecha.
- **Pestaña 1: General:**
  - *Switches Operativos:* `Estado Global` y `Operatividad Global` (editables por defecto; bloqueados e inactivos si hay fecha de baja).
  - *Switches de Clasificación:* `Código único similar`, `Reubicación`, `Ran sharing`.
  - *Estación General:* Input `Nombre de Estación` (editable solo con permiso específico, sin botón de generar nombres), `Tipo de estación` (permite recategorizar), `Medio Tx`, `Fecha de baja de sitio` (datepicker sensible protegido por permiso), `Tipo Adquisición`, `Propietario Servicio`, `Fecha última de tráfico` y Badge de Tráfico.
  - *Estación Móvil (Condicional):* Activa solo si tipo es celular (`EB`/`EBC` o `HBTS`).
  - *Ubicación:* Gobernado por `Editar leyenda de ubicación`. Contiene dirección, coordenadas decimales y cascada geográfica. `Código Ubigeo` (10 dígitos) y `Tipo de Zona` siempre en solo lectura.
- **Pestaña 2: Torre:**
  - Gobernado por `Editar leyenda de torre`. Selectores de ubicación (Indoor/Outdoor), clasificación (Greenfield/Rooftop), tipología estructural, alturas en metros decimales y cascada de mimetizado.
- **Pestaña 3: Propietario:**
  - Términos contractuales y matriz de 5 componentes patrimoniales.

### 5.3 Modal Informativo de Guardado Satisfactorio (`RN-SIT-030`)
- Ventana modal compacta centrada con icono de check verde.
- Mensaje oficial: *"Los datos han sido guardados satisfactoriamente."* (`MSG-SIT-SUC-002`).
- Botón primario: **"Aceptar"**. Al pulsarse, cierra el modal y recarga la grilla.

### 5.4 Pantalla de Detalle de Log (`/uniquecodes/logdetails/{codigo}`)
- Cabecera con botón de retorno: **"Volver a Códigos Únicos"**.
- Identificación del sitio: `Código Único: PI00901 - Nombre: PIURA_CENTRO_1`.
- Tabla de eventos de auditoría ordenada cronológicamente en forma descendente:
  - Columnas: `Fecha y Hora`, `Usuario`, `Valores Anteriores`, `Valores Nuevos`.
  - Muestra la comparativa exacta de campos modificados (ej. `Estado del sitio: Activo` $\rightarrow$ `Estado: Inactivo`, `Fecha baja: 10-09-2026`).

---

## 6. Posibles Escenarios Operativos

| ID Escenario | Rol / Permisos del Usuario | Acción en Edición | Comportamiento Esperado |
| :--- | :--- | :--- | :--- |
| **ESC-01** | Gestor con permiso `Edit fecha baja sitio` | Ingresa fecha de baja válida en un sitio activo | Estado pasa a Inactivo y Operatividad a Inoperativo de forma automática. Ambos switches se bloquean. Al guardar emite `MSG-SIT-SUC-002`. |
| **ESC-02** | Gestor con permiso `Edit fecha baja sitio` | Borra fecha de baja preexistente | Switches de Estado y Operatividad se desbloquean y vuelven a ser editables manualmente por el usuario. |
| **ESC-03** | Gestor con permisos base sin `Editar leyenda de torre` | Intenta modificar altura de torre | Pestaña Torre se muestra en solo lectura. Controles deshabilitados. Petición directa al backend rechazada con `HTTP 403 Forbidden` (`MSG-SIT-ERR-009`). |
| **ESC-04** | Gestor con permiso `Editar nombre de estación` | Cambia nombre por uno que ya existe en otro sitio | Al presionar GUARDAR, backend detecta colisión y rechaza con `HTTP 409 Conflict` (`MSG-SIT-ERR-007`). |
| **ESC-05** | Gestor con permiso base | Modifica fecha de tráfico a hace 15 días | Al guardar exitosamente, la columna Tráfico en la grilla y el modal actualizan el badge a verde ("Con tráfico"). |
| **ESC-06** | Gestor realiza cambios y falla base de datos de log | Presiona GUARDAR | Ocurre rollback transaccional completo del sitio y se emite `MSG-SIT-ERR-013`. Ningún cambio se persiste. |

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
Feature: Edición y Actualización de Atributos de Código Único

  Background:
    Given un usuario autenticado en la plataforma Sites Inventory
    And el sitio con Código Único "PI00901" existe en el inventario con Estado "Activo" y Operatividad "Operativo"
    And el usuario se encuentra visualizando la grilla principal de Códigos Únicos

  @HU-SIT-004 @smoke @happy_path
  Scenario: Actualización exitosa de atributos generales y componentes por gestor autorizado
    Given el usuario posee el permiso "Editar código único"
    When despliega el menú contextual de la fila del sitio "PI00901"
    And selecciona la opción "Editar Código"
    Then el sistema abre el formulario modal precargando los datos vigentes del sitio
    And los campos "Código Único", "Código Ubigeo" y "Tipo de Zona" se encuentran bloqueados en solo lectura
    When el usuario modifica el campo "Medio Tx" seleccionando "MICROONDAS"
    And en la pestaña "Propietario" modifica la Razón Social del Piso a "INMOBILIARIA NORTE S.A."
    And pulsa el botón "GUARDAR"
    Then el sistema valida las secciones y persiste los cambios atómicamente
    And inserta un registro en la bitácora de auditoría con la comparativa de valores anteriores y nuevos
    And despliega la ventana modal informativa con el mensaje "Los datos han sido guardados satisfactoriamente." (MSG-SIT-SUC-002)
    When el usuario pulsa "Aceptar" en la ventana modal
    Then el modal se cierra y la fila del sitio "PI00901" en la grilla muestra Medio Tx "MICROONDAS"

  @HU-SIT-004 @reactivity @baja_sitio
  Scenario: Asignación de Fecha de Baja fuerza Inactividad e Inoperatividad con bloqueo de controles
    Given el usuario posee el permiso específico "Edit fecha baja sitio"
    And tiene abierto el modal de edición del sitio "PI00901"
    When ingresa en el campo Fecha de baja de sitio el valor "10/09/2026"
    Then automáticamente el switch "Estado Global" conmuta a "Inactivo"
    And automáticamente el switch "Operatividad Global" conmuta a "Inoperativo"
    And ambos switch toggles se bloquean y quedan deshabilitados para edición manual
    When el usuario pulsa "GUARDAR" y confirma el diálogo modal
    Then en la grilla principal la fila del sitio "PI00901" actualiza las columnas Estado a "Inactivo" y Operatividad a "Inoperativo"

  @HU-SIT-004 @reactivity @reversion_baja
  Scenario: Eliminación de Fecha de Baja restaura la editabilidad de switches de Estado y Operatividad
    Given el sitio en edición tiene registrada una Fecha de baja y los switches de Estado y Operatividad están bloqueados
    When el usuario con permiso "Edit fecha baja sitio" limpia el campo Fecha de baja de sitio
    Then los switch toggles "Estado Global" y "Operatividad Global" se vuelven a habilitar inmediatamente para edición manual

  @HU-SIT-004 @security @rbac
  Scenario: Restricción de edición en secciones Torre y Ubicación por falta de permisos específicos
    Given el usuario cuenta con "Editar código único" pero no posee "Editar leyenda de ubicación" ni "Editar leyenda de torre"
    When abre el modal de edición del sitio "PI00901"
    Then la sección "Ubicación" muestra todos sus inputs y selectores en modo solo lectura
    And la pestaña "Torre" se presenta completamente deshabilitada en modo solo lectura
    And si se intenta enviar una petición de modificación sobre estos campos, el backend responde con HTTP 403 Forbidden y MSG-SIT-ERR-009

  @HU-SIT-004 @conflict @negative
  Scenario: Rechazo por colisión de Nombre de Estación al editar
    Given el usuario cuenta con el permiso "Editar nombre de estación"
    And existe otro sitio registrado con Nombre de Estación "PIURA_MIRAFLORES_1"
    When modifica el Nombre de Estación del sitio en edición a "PIURA_MIRAFLORES_1" y pulsa "GUARDAR"
    Then el backend rechaza la actualización retornando HTTP 409 Conflict
    And la interfaz despliega el mensaje de error "El nombre de estación o código único ya se encuentra registrado en el inventario." (MSG-SIT-ERR-007)

  @HU-SIT-004 @audit @happy_path
  Scenario: Visualización de eventos de auditoría en pantalla Log Details
    Given un sitio "PI00901" con modificaciones previas registradas
    When el usuario selecciona la opción "Ver Log de Código" desde la grilla
    Then el sistema navega a la ruta "/uniquecodes/logdetails/PI00901"
    And presenta la tabla de auditoría ordenada cronológicamente en forma descendente
    And muestra las columnas Fecha y Hora, Usuario, Valores Anteriores y Valores Nuevos con el desglose exacto de cambios
```

---

## 8. Evidencias Visuales y Referencias As-Is

### 8.1 Referencia Visual 01: Menú Contextual de Grilla con Opción "Editar Código"
* **Archivo local:** [`assets/HU-SIT-004-ref01-grilla-accion-editar.png`](assets/HU-SIT-004-ref01-grilla-accion-editar.png)  
* **Descripción Funcional:** Muestra la grilla general de Códigos Únicos con el menú contextual de fila desplegado sobre el sitio `PI00901`, evidenciando la opción interactiva "Editar Código" junto a "Ver Detalle" y "Ver Log de Código".

### 8.2 Referencia Visual 02: Modal de Edición con Evaluación de Permisos RBAC
* **Archivo local:** [`assets/HU-SIT-004-ref02-formulario-edicion-permisos.png`](assets/HU-SIT-004-ref02-formulario-edicion-permisos.png)  
* **Descripción Funcional:** Muestra el modal de edición del sitio `PI00901` con los switch toggles de Estado y Operatividad, los campos generales editables, el bloqueo condicional de Estado y Operatividad ante el ingreso de Fecha de Baja, y las pestañas Ubicación, Torre y Propietario en evaluación de permisos.

### 8.3 Referencia Visual 03: Modal Informativo de Guardado Satisfactorio
* **Archivo local:** [`assets/HU-SIT-004-ref03-modal-guardado-satisfactorio.png`](assets/HU-SIT-004-ref03-modal-guardado-satisfactorio.png)  
* **Descripción Funcional:** Muestra la ventana emergente modal informativa con el mensaje *"Los datos han sido guardados satisfactoriamente."* (`MSG-SIT-SUC-002`) y botón de confirmación "Aceptar".

### 8.4 Referencia Visual 04: Pantalla de Trazabilidad y Detalle de Log (`/uniquecodes/logdetails/{codigo}`)
* **Archivo local:** [`assets/HU-SIT-004-ref04-log-details-auditoria.png`](assets/HU-SIT-004-ref04-log-details-auditoria.png)  
* **Descripción Funcional:** Muestra la pantalla de auditoría del sitio `PI00901` con la grilla de logs listando fecha/hora, usuario, y la comparación estructurada entre Valores Anteriores y Valores Nuevos.

---

## 9. Dependencias Funcionales

- **Dependencias Previas:**
  - `HU-SIT-001` (Consulta y Listado de Códigos Únicos): Grilla donde reside la acción de menú "Editar Código" y "Ver Log de Código".
  - `HU-SIT-003` (Creación manual de Código Único de Sitio): Define el modelo base de campos de las 3 pestañas.
  - Dominio `usuarios`: Catálogo de roles y permisos RBAC (`Editar código único`, `Edit fecha baja sitio`, etc.).
- **Impacto Subsecuente:**
  - `HU-SIT-002` (Ficha Técnica Detalle): Refleja los atributos actualizados de inmediato en modo consulta.
  - Obras y Despliegue: Si un sitio es dado de baja, se restringe la emisión de nuevos Itemplans sobre él.

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

### Definition of Ready (DoR) Funcional
- [x] Reglas `RN-SIT-027` a `RN-SIT-031` formalizadas en glosario SSOT.
- [x] Matriz de permisos RBAC granular acordada con el Product Owner y equipo de seguridad.
- [x] Casuística de bloqueo reactivo por Fecha de Baja documentada y validada.
- [x] Catálogo de mensajes `MSG-SIT` validado sin textos no estandarizados.
- [x] Escenarios BDD Gherkin estructurados cubriendo casos positivos, reactividad, permisos y auditoría.

### Definition of Done (DoD) Funcional
- [ ] Formulario modal de edición con precarga asíncrona de datos implementado en Angular 17.
- [ ] Evaluación reactiva de permisos RBAC operando en componentes frontend y filtros de API.
- [ ] Bloqueo y desbloqueo de switches de Estado y Operatividad comprobado funcionalmente.
- [ ] Modal informativo de guardado satisfactorio desplegado y refresco de grilla verificado.
- [ ] Pantalla de Log Details operativa con visualización cronológica de cambios.
- [ ] Aprobación formal del Product Owner tras demo en ambiente de Staging.
