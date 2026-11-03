---
id: HU-SIT-042
title: "Especificación Funcional: Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular"
domain: sites_inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-042 -- Especificación Funcional: Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-042
* **Título:** Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular
* **Épica:** Gestión de Catálogo Maestro de Controladores de Red Móvil (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación, Roles y Permisos RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos), HU-SIT-013 (Consulta y Edición de Celdas), HU-SIT-040 (Visualización y Búsqueda de Controladores), HU-SIT-041 (Creación Dinámica de Controladores)
* **Prioridad:** Media
* **Estado:** Generated (Generado - Pendiente de Validación Funcional)
* **Fecha de Emisión:** 2026-11-03

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-11-03 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado, incorporando acuerdos de auditoría: permiso oficial de edición (ID 118), modal interactivo con precarga de nombre, cierre directo sin diálogo confirmatorio (descarte de MSG-SIT-CNF-009), soporte de guiones medios, bajos y barras, validación de unicidad en base de datos evaluada on-submit excluyendo el ID propio, inmutabilidad de la clave del controlador y refresco reactivo de fila en grilla sin recarga total. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En la infraestructura de red móvil nacional gestionada por Sites Inventory, los controladores concentran y orquestan jerárquicamente las estaciones base (BTS/NodeB), sus sectores de radiodifusión y las celdas de cobertura:
* **Controladores BSC (Base Station Controller):** Gestionan los canales radioeléctricos y enlaces en tecnologías 2G / GSM.
* **Controladores RNC (Radio Network Controller):** Administran recursos de espectro, potencia y traspasos de llamadas en tecnologías 3G / UMTS.

Con frecuencia, cambios en la topología operativa, reasignaciones de áreas técnicas, modernizaciones de vendor (Ericsson, Huawei, Nokia) o simples erratas tipográficas en el ingreso inicial exigen corregir o actualizar la denominación de un controlador ya existente. 

La modificación de este catálogo debe realizarse con estrictas garantías de consistencia:
1. No alterar los identificadores internos del sistema para evitar la desvinculación o pérdida de relación de las cientos de celdas y sectores que operan bajo dicho controlador.
2. Evitar nombres duplicados que confundan la sectorización o distorsionen los reportes regulatorios entregados ante el Ministerio de Transportes y Comunicaciones (MTC).
3. Asegurar una experiencia de usuario rápida y sin fricción innecesaria que actualice la vista de trabajo de forma reactiva.

### 2.2 Solución Propuesta
Digitalizar y optimizar la funcionalidad de **Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular**:
1. **Acceso Contextual Controlado:** Opción `✏️ Editar controlador` accesible dentro del menú contextual de tres puntos (`⋮`) de cada fila de la grilla de controladores (`HU-SIT-040`), visible únicamente si el usuario cuenta con el permiso oficial `Editar controladores` (`RN-SIT-206`).
2. **Modal Interactivo de Edición:** Ventana modal emergente titulada `Editar controlador` con un único campo de texto `Nombre controlador` precargado con la denominación vigente del registro seleccionado.
3. **Cierre Rápido y Descarte Directo:** Si el usuario pulsa el botón de cierre en cruz (`✕`), la tecla `Escape` o hace clic en el área bloqueante externa, el modal se cierra directamente descartando los cambios en memoria sin desplegar cuadros de confirmación interactiva (`RN-SIT-218`).
4. **Flexibilidad Nomenclatural:** Autorización de nombres de hasta 50 caracteres conteniendo caracteres alfanuméricos, espacios, guiones medios (`-`), guiones bajos (`_`) y barras (`/`) (ej: `BSC_01-HLV`, `RNC-01_HTR`, `BSC/01`, `Controlador prueba 1`) (`RN-SIT-216`).
5. **Validación de Unicidad On-Submit:** Evaluación de unicidad insensible a mayúsculas/minúsculas contra el catálogo maestro excluyendo expresamente el identificador propio del controlador, activándose únicamente al presionar el botón `Guardar` (`RN-SIT-219`).
6. **Integridad Relacional Preservada:** Actualización exclusiva del atributo de nombre descriptivo, manteniendo intactas todas las relaciones de celdas, sectores y portadoras asociadas (`RN-SIT-220`).
7. **Persistencia, Auditoría y Refresco Reactivo:** Deshabilitación de botón con indicador de carga `MSG-SIT-INF-023` (*"Cargando..."*), registro de auditoría de usuario modificador, notificación flotante de éxito `MSG-SIT-SUC-017` (*"Controlador guardado exitosamente"*), cierre automático del modal y refresco puntual de la celda intervenida en la grilla sin recargar la página completa ni resetear la paginación (`RN-SIT-221`).

### 2.3 Valor de Negocio y Beneficios
* **Calidad y Homologación de Datos:** Nombres estandarizados y alineados con los sistemas de gestión de red (OSS/EMS) y reportes regulatorios nacionales.
* **Integridad Garantizada:** Continuidad operativa de todo el árbol celular asociado sin riesgo de huérfanos o desconfiguración de radiofrecuencia.
* **Agilidad y Ergonomía Operativa:** Interfaz reactiva en Angular 17+ que proporciona feedback inmediato y preserva el contexto de trabajo del operador.

---

## 3. Actores y Matriz de Permisos (RBAC)

### 3.1 Actores del Proceso

| Actor / Rol | Tipo de Usuario | Responsabilidad Operativa en la Edición de Controladores |
| :--- | :--- | :--- |
| **Gestor de Despliegue Móvil** | Personal Interno Autorizado | Actualiza denominaciones de controladores ante reconfiguraciones de despliegue. |
| **Administrador Técnico de Inventario** | Personal Interno | Gestiona el catálogo maestro y audita la coherencia de la nomenclatura nacional. |
| **Planificador de Red Móvil** | Personal Interno Autorizado | Ajusta nombres de nodos BSC/RNC en modernizaciones zonales. |
| **Usuario Solo Consulta / Operador Base** | Personal Interno / Externo | Consulta el catálogo sin facultades de modificación; opción contextual oculta. |

### 3.2 Matriz de Autorización RBAC

| Rol / Perfil | Permiso Requerido | ¿Visualiza Opción "Editar controlador"? | ¿Autorizado a Guardar? | Comportamiento del Sistema |
| :--- | :--- | :---: | :---: | :--- |
| **Administrador / Soporte TI** | `Editar controladores` (ID 118) | **Sí** | **Sí** | Despliega opción en menú de fila, abre modal y persiste cambios. |
| **Gestor de Despliegue Móvil** | `Editar controladores` (ID 118) | **Sí** | **Sí** | Despliega opción en menú de fila, abre modal y persiste cambios. |
| **Planificador de Red (con permiso)** | `Editar controladores` (ID 118) | **Sí** | **Sí** | Despliega opción en menú de fila, abre modal y persiste cambios. |
| **Operador Consulta (sin permiso)** | Ninguno de edición | **No** | **No** | Opción oculta en el menú de fila; llamada directa por API responde `HTTP 403` (`MSG-SIT-ERR-146`). |

---

## 4. Interfaz de Usuario y Matriz de Componentes

### 4.1 Grilla Principal de Controladores (Punto de Partida)

| Control en Pantalla | Tipo de Componente | Ubicación | Comportamiento Funcional |
| :--- | :--- | :--- | :--- |
| **Columna Acción (`⋮`)** | Botón Icono Desplegable | Primera columna de cada fila | Al hacer clic, despliega un menú flotante tipo popover con las acciones disponibles para dicho registro (`RN-SIT-211`). |
| **Opción "Editar controlador"** | Ítem de Menú Contextual | Dentro del popover de acciones | Acompañado por ícono de lápiz. Visible solo si el usuario cuenta con permiso `Editar controladores`. Al hacer clic, abre la ventana modal de edición precargando el registro (`RN-SIT-206`). |
| **Columna Nombre** | Texto Plano | Segunda columna de la fila | Exhibe la denominación actual del controlador (ej: `BSC05HLV`, `RNC21HTR`). Tras la edición exitosa, esta celda se actualiza reactivamente en pantalla. |
| **Barra de Paginación** | Componente de Paginación | Pie de la grilla | Conserva la página actual y el contador total intactos tras la modificación de un registro (`RN-SIT-221`). |

### 4.2 Ventana Modal `Editar controlador`

| Control / Elemento | Tipo de Componente | ¿Obligatorio? | Comportamiento Funcional en Pantalla |
| :--- | :--- | :---: | :--- |
| **Título del Modal** | Encabezado fijo | No | Presenta el título en negrita: `Editar controlador`. |
| **Botón Cerrar (`✕`)** | Botón Icono en Esquina | No | Ubicado en la esquina superior derecha. Cierra la ventana modal de inmediato descartando cualquier cambio en memoria sin solicitar confirmación interactiva (`RN-SIT-218`). |
| **Nombre controlador** | Campo de Entrada de Texto | **Sí** | Precarga la denominación actual del controlador seleccionado. Permite edición de caracteres alfanuméricos, espacios, guiones medios (`-`), guiones bajos (`_`) y barras (`/`) hasta 50 caracteres (`RN-SIT-216`). Aplica saneamiento de espacios (`trim()`). |
| **Botón Guardar** | Botón Primario de Acción | **Sí** | Despacha la solicitud de actualización. Durante el procesamiento se deshabilita preventivamente y exhibe spinner con texto transitorio `MSG-SIT-INF-023` (*"Cargando..."*). |

---

## 5. Flujo de Trabajo Funcional

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Listado Maestro"]) --> ClickMenu["Usuario hace clic en menú de fila '⋮'"]
    ClickMenu --> EvaluarPermiso{"¿Cuenta con permiso<br>'Editar controladores'?"}
    
    EvaluarPermiso -- "No" --> OcultarOpcion["Opción 'Editar controlador' no visible"]
    OcultarOpcion --> FinSinAcceso(["🔴 Fin: Sin Acción de Edición"])
    
    EvaluarPermiso -- "Sí" --> MostrarOpcion["Muestra opción 'Editar controlador' con ícono de lápiz"]
    MostrarOpcion --> ClickEditar["Usuario selecciona 'Editar controlador'"]
    
    ClickEditar --> AbrirModal["Abre modal 'Editar controlador'<br>con Nombre precargado"]
    AbrirModal --> DecisionUsuario{"¿Qué acción ejecuta<br>el usuario?"}
    
    DecisionUsuario -- "Cierra con '✕', Escape<br>o Clic Fuera" --> DescarteDirecto["Cierra modal directamente<br>descartando cambios"]
    DescarteDirecto --> FinCancelado(["🔴 Fin: Operación Cancelada"])
    
    DecisionUsuario -- "Edita texto y<br>pulsa 'Guardar'" --> ValidarCliente{"¿Texto válido tras trim?<br>(No vacío, <= 50 chars,<br>caracteres autorizados)"}
    
    ValidarCliente -- "No: Vacío" --> ErrorVacio["Resalta campo en rojo y emite:<br>'El nombre del controlador es obligatorio.'<br>(MSG-SIT-ERR-149)"]
    ErrorVacio --> AbrirModal
    
    ValidarCliente -- "No: Inválido / > 50 chars" --> ErrorFormato["Resalta campo en rojo y emite:<br>'El nombre no cumple formato o longitud'<br>(MSG-SIT-ERR-153)"]
    ErrorFormato --> AbrirModal
    
    ValidarCliente -- "Sí: Válido" --> EstadoCargando["Deshabilita botón 'Guardar' y<br>muestra 'Cargando...' (MSG-SIT-INF-023)"]
    EstadoCargando --> InvocarBackend["Envía petición de actualización con ID y nuevo nombre"]
    
    InvocarBackend --> EvaluarUnicidad{"¿Existe otro controlador<br>con el mismo nombre<br>(excluyendo el propio ID)?"}
    
    EvaluarUnicidad -- "Sí: Duplicado en catálogo" --> ErrorDuplicado["Backend retorna HTTP 409 Conflict.<br>Emite: 'Ya existe un controlador registrado...'<br>(MSG-SIT-ERR-151)"]
    ErrorDuplicado --> MantenerModal["Mantiene modal abierto para corrección"]
    MantenerModal --> AbrirModal
    
    EvaluarUnicidad -- "No: Nombre disponible o idéntico" --> PersistirCambio["Actualiza nombre, usuario modificador<br>y marca de tiempo en catálogo"]
    PersistirCambio --> PublicarKafka["Publica evento 'ControladorActualizadoEvent' en Kafka"]
    PublicarKafka --> MostrarToast["Despliega Toast de éxito:<br>'Controlador guardado exitosamente'<br>(MSG-SIT-SUC-017)"]
    MostrarToast --> CerrarModalAuto["Cierra modal automáticamente"]
    CerrarModalAuto --> RefrescarFila["Actualiza celda de la fila en la grilla<br>sin recargar página completa"]
    RefrescarFila --> FinExitoso(["🟢 Fin: Controlador Actualizado Satisfactoriamente"])
```

---

## 6. Reglas de Negocio y Validaciones Funcionales

### `RN-SIT-206` -- Seguridad, Autorización RBAC y Visibilidad de Controles en Catálogo de Controladores
* **Descripción:** Controla la visibilidad y ejecución de acciones operativas sobre el catálogo de controladores:
  1. La opción `Editar controlador` dentro del menú flotante de fila (`⋮`) solo se renderiza activa si el usuario cuenta con el permiso explícito `Editar controladores` (código legacy 118, claim `sites:controllers:edit`).
  2. Si el usuario no dispone de dicho permiso, la opción se oculta automáticamente del menú contextual.
  3. Si un usuario sin el permiso requerido intenta invocar directamente el servicio de actualización, el backend rechaza la petición con código `HTTP 403 Forbidden` y emite `MSG-SIT-ERR-146` (*"No cuenta con los permisos necesarios para editar controladores."*).
* **Tipo:** Seguridad y Control de Acceso (RBAC) / Frontend y Backend.

### `RN-SIT-216` -- Restricciones de Formato, Longitud y Sanitización de Nombres de Controladores
* **Descripción:** Define los límites sintácticos y estructurales permitidos para el nombre de controlador:
  1. **Longitud Máxima:** La denominación admite un máximo estricto de 50 caracteres alfanuméricos.
  2. **Juego de Caracteres Autorizados:** Se permite el uso de letras (mayúsculas y minúsculas sin acentos), números (0-9), espacios simples, guiones medios (`-`), guiones bajos (`_`) y barras inclinadas (`/`) (ej: `BSC_01-HLV`, `RNC-01_HTR`, `BSC/01`, `Controlador prueba 1`).
  3. **Sanitización Obligatoria:** El sistema filtra y rechaza caracteres de control, comillas simples o dobles, símbolos de puntuación no autorizados (`<`, `>`, `;`, `%`, `&`, `$`, `#`) e intentos de inyección de código.
  4. **Mensaje de Invalidez:** Si el texto ingresado no cumple con el formato o excede los 50 caracteres, se emite `MSG-SIT-ERR-153` (*"El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos)."*).
* **Tipo:** Validación de Entrada y Calidad de Datos / Frontend y Backend.

### `RN-SIT-218` -- Obligatoriedad, Limpieza y Descarte Directo de Nombre en Edición
* **Descripción:** Regula la obligatoriedad de captura y las opciones ergonómicas de cancelación del modal:
  1. **Obligatoriedad Mandatoria:** El campo `Nombre controlador` no puede quedar en blanco, nulo ni compuesto únicamente por caracteres de espacio.
  2. **Saneamiento Automático (Trim):** El sistema elimina automáticamente los espacios en blanco ubicados al inicio y al final de la cadena de texto ingresada.
  3. **Bloqueo Preventivo:** Si el usuario borra la denominación y presiona `Guardar`, el frontend bloquea el envío, resalta el campo en rojo y emite `MSG-SIT-ERR-149` (*"El nombre del controlador es obligatorio."*).
  4. **Descarte Directo sin Confirmación:** Si el usuario hace clic en el botón de cierre en cruz (`✕`), pulsa la tecla `Escape` o hace clic en el área exterior bloqueante (backdrop), la ventana modal se cierra de inmediato descartando cualquier cambio en memoria sin solicitar diálogo interactivo de confirmación (`MSG-SIT-CNF-009` queda formalmente descartado).
* **Tipo:** Validación de Formulario y Ergonomía UX / Frontend.

### `RN-SIT-219` -- Validación de Unicidad en Modificación Excluyendo Registro Propio
* **Descripción:** Asegura que la nueva denominación asignada no colisione con ningún otro controlador del catálogo maestro:
  1. **Exclusión del Registro Propio:** La verificación de unicidad en el catálogo maestro comprueba que no exista otro registro activo con el mismo nombre, excluyendo expresamente el identificador del controlador en edición.
  2. **Insensibilidad a Mayúsculas/Minúsculas:** La comprobación se ejecuta normalizando la denominación a mayúsculas y eliminando espacios extremos, impidiendo registros homónimos por variación tipográfica (ej: `BSC05HLV` vs `bsc05hlv`).
  3. **Tolerancia a Sin Cambios:** Si el usuario abre el modal y presiona `Guardar` manteniendo el mismo nombre vigente, la validación reconoce que corresponde al mismo registro y permite completar la operación satisfactoriamente sin generar falso positivo por duplicidad.
  4. **Evaluación On-Submit:** La validación de duplicidad contra el catálogo se ejecuta de forma síncrona al momento de hacer clic en el botón `Guardar` (evento on-submit), no requiriéndose validación asíncrona preventiva en tiempo real ni al desenfocar el campo (`onBlur`).
  5. **Rechazo por Colisión:** Si el nombre ingresado coincide con el de otro controlador registrado, el backend bloquea la actualización con `HTTP 409 Conflict` y despliega `MSG-SIT-ERR-151` (*"Ya existe un controlador registrado con el nombre '{nombre_controlador}'."*), manteniendo el modal abierto para su corrección.
* **Tipo:** Integridad de Datos y Validación de Negocio / Backend.

### `RN-SIT-220` -- Integridad Referencial y Preservación de Clave Primaria en Edición
* **Descripción:** Garantiza la estabilidad relacional de todo el inventario de telecomunicaciones celulares:
  1. **Inmutabilidad de la Clave Primaria:** La operación de edición actualiza estrictamente el atributo descriptivo de nombre del controlador, permaneciendo completamente inalterable su identificador único de catálogo.
  2. **Preservación de Vínculos Relacionales:** Todas las celdas, sectores de radiodifusión, portadoras y estaciones asociadas a dicho controlador mantienen intacta su vinculación técnica.
  3. **Propagación Inmediata:** Toda consulta, formulario de alta/edición de celdas (`HU-SIT-013`), importador masivo (`HU-SIT-014`) y reporte del sistema refleja de manera inmediata la nueva denominación a través de la relación ya establecida, sin requerir migraciones ni procesos de sincronización masiva.
* **Tipo:** Integridad de Datos y Arquitectura Relacional / Backend.

### `RN-SIT-221` -- Persistencia, Auditoría, Cierre Automático y Refresco Reactivo en Edición
* **Descripción:** Define el ciclo de vida del modal, la trazabilidad del cambio y la sincronización visual de la grilla:
  1. **Feedback Visual de Procesamiento:** Al pulsar `Guardar`, el botón entra en estado deshabilitado exhibiendo un spinner y el texto transitorio `MSG-SIT-INF-023` (*"Cargando..."*), previniendo envíos dobles involuntarios.
  2. **Auditoría de Modificación:** Durante el guardado, el sistema actualiza la fecha y hora exacta del cambio y captura el usuario autenticado a partir del token de sesión para fines de trazabilidad y auditoría técnica.
  3. **Notificación Flotante de Éxito:** Al completar la persistencia exitosa (`HTTP 200 OK`), se despliega una notificación flotante (toast) en la cabecera superior central con el mensaje oficial `MSG-SIT-SUC-017` (*"Controlador guardado exitosamente"*).
  4. **Cierre Automático del Modal:** La ventana modal se cierra de forma automática e inmediata.
  5. **Refresco Reactivo de Fila:** La grilla principal actualiza de forma reactiva la denominación en la celda de la fila intervenida sin recargar la página completa (`window.location.reload()` prohibido) y manteniendo la página actual del paginador.
  6. **Manejo de Errores Inesperados:** Si ocurre un fallo en el servidor o timeout de red (`HTTP 500`), el modal permanece abierto conservando el texto ingresado, el botón se rehabilita y se despliega `MSG-SIT-ERR-154` (*"Ocurrió un error al intentar actualizar el controlador. Por favor, intente nuevamente."*).
* **Tipo:** Comportamiento Funcional (UX), Reactividad y Resiliencia / Frontend y Backend.

### `RN-SIT-005` -- Segregación de Datos y Multitenancy Compartido
* **Descripción:** Los controladores de red celular son entidades transversales a nivel nacional compartidas para la operación móvil de Telefónica e Integratel; su acceso y modificación se gobiernan estrictamente mediante las matrices de permisos RBAC del sistema.
* **Tipo:** Gobernanza y Control de Acceso / Transversal.

---

## 7. Catálogo de Mensajería del Sistema

| Código de Mensaje | Tipo | Ubicación / Visualización | Texto Literal Oficial | Evento Disparador |
| :--- | :--- | :--- | :--- | :--- |
| **`MSG-SIT-SUC-017`** | Éxito | Notificación Toast superior central (fondo blanco, borde verde) | *"Controlador guardado exitosamente"* | Confirmación exitosa de la actualización en catálogo (`HTTP 200 OK`). |
| **`MSG-SIT-INF-023`** | Informativo | Dentro del botón `Guardar` con spinner activo | *"Cargando..."* | Procesamiento transitorio de la petición hacia el servidor. |
| **`MSG-SIT-ERR-149`** | Error Validación | Texto en rojo bajo el campo `Nombre controlador` | *"El nombre del controlador es obligatorio."* | Intento de presionar `Guardar` con el campo en blanco o solo espacios tras trim. |
| **`MSG-SIT-ERR-153`** | Error Validación | Texto en rojo bajo el campo `Nombre controlador` | *"El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos)."* | Entrada superior a 50 caracteres o con caracteres no autorizados. |
| **`MSG-SIT-ERR-151`** | Error Negocio | Modal / Alerta contextual en cabecera del modal | *"Ya existe un controlador registrado con el nombre '{nombre_controlador}'."* | Rechazo por colisión de unicidad contra otro controlador (`HTTP 409 Conflict`). |
| **`MSG-SIT-ERR-154`** | Error Sistema | Notificación Toast superior de error (fondo blanco, borde rojo) | *"Ocurrió un error al intentar actualizar el controlador. Por favor, intente nuevamente."* | Error transaccional en servidor o timeout de comunicación (`HTTP 500`). |
| **`MSG-SIT-ERR-146`** | Error Seguridad | Notificación Toast / Alerta de acceso | *"No cuenta con los permisos necesarios para editar controladores."* | Invocación al servicio de edición por usuario no autorizado (`HTTP 403 Forbidden`). |
| **`MSG-SIT-CNF-009`** | Confirmación | **Descartado formalmente** | *[No se implementa por acuerdo funcional de descarte directo]* | Cierre del modal por ✕, Escape o click-outside se realiza de forma directa sin confirmación. |

---

## 8. Criterios de Aceptación BDD (Escenarios Gherkin)

```gherkin
Feature: Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular

  Background:
    Given el usuario ha iniciado sesión en la plataforma Sites Inventory
    And cuenta con permisos de acceso y lectura al submódulo "CONTROLADORES" de Cell Inventory

  @smoke @edit @happy_path
  Scenario: Modificación exitosa del nombre de un controlador existente con refresco reactivo
    Given el usuario cuenta con el permiso oficial "Editar controladores" (ID: 118)
    And se encuentra en la grilla principal de controladores visualizando la fila de "BSC05HLV"
    When hace clic sobre el menú de acciones de la fila "⋮"
    And selecciona la opción "Editar controlador"
    Then el sistema despliega la ventana modal "Editar controlador"
    And el campo "Nombre controlador" se encuentra precargado con el valor "BSC05HLV"
    When el usuario modifica el texto ingresando "BSC05_HLV_MOD"
    And hace clic en el botón "Guardar"
    Then el botón entra en estado deshabilitado mostrando el texto "Cargando..." (MSG-SIT-INF-023)
    And el backend actualiza la denominación a "BSC05_HLV_MOD" registrando el usuario modificador y la fecha de cambio
    And se presenta la notificación Toast de confirmación "Controlador guardado exitosamente" (MSG-SIT-SUC-017)
    And la ventana modal se cierra automáticamente
    And la celda correspondiente en la grilla principal refleja el nuevo nombre "BSC05_HLV_MOD" sin recargar la página

  @edit @no_change @happy_path
  Scenario: Guardado sin modificaciones nominales concluyendo exitosamente la operación
    Given el usuario con permiso "Editar controladores" tiene abierto el modal "Editar controlador" para "BSC05HLV"
    When no altera el texto del campo y presiona el botón "Guardar"
    Then el sistema comprueba la unicidad excluyendo el propio identificador del controlador
    And la actualización concluye exitosamente desplegando "Controlador guardado exitosamente" (MSG-SIT-SUC-017)
    And el modal se cierra automáticamente manteniendo intacta la grilla

  @validation @empty_field @negative
  Scenario: Bloqueo preventivo al intentar guardar el controlador con nombre vacío o solo espacios
    Given el usuario tiene abierto el modal "Editar controlador"
    When borra completamente el contenido del campo "Nombre controlador"
    And hace clic en el botón "Guardar"
    Then el sistema detiene el envío antes de llamar al servidor
    And resalta el campo de texto con borde de error
    And muestra el mensaje de validación "El nombre del controlador es obligatorio." (MSG-SIT-ERR-149)
    And la ventana modal permanece abierta conservando el foco en el campo

  @validation @duplicate_name @negative
  Scenario: Bloqueo por intento de asignar un nombre que ya pertenece a otro controlador activo
    Given que existe previamente en el catálogo otro controlador registrado con la denominación "BSC09HLV"
    And el usuario está editando el controlador "BSC05HLV"
    When modifica el campo ingresando "bsc09hlv"
    And hace clic en el botón "Guardar"
    Then el servidor identifica la colisión de nombres insensible a mayúsculas
    And responde con código HTTP 409 Conflict
    And se presenta el mensaje de error "Ya existe un controlador registrado con el nombre 'bsc09hlv'." (MSG-SIT-ERR-151)
    And la ventana modal permanece abierta conservando el texto digitado para que el usuario pueda corregirlo

  @validation @invalid_format @negative
  Scenario: Validación de formato al ingresar caracteres prohibidos o exceder 50 caracteres
    Given el usuario se encuentra en el modal "Editar controlador"
    When ingresa un nombre con caracteres no autorizados "BSC#01;DROP" o que supera los 50 caracteres
    And hace clic en el botón "Guardar"
    Then el sistema bloquea el envío
    And muestra el mensaje "El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos)." (MSG-SIT-ERR-153)

  @ui @cancellation
  Scenario Outline: Descarte directo y cierre inmediato del modal sin confirmación interactiva
    Given el usuario ha modificado el nombre del controlador en el modal
    When el usuario ejecuta la acción de salida "<accion_salida>"
    Then la ventana modal se cierra de forma inmediata sin desplegar cuadros de diálogo de confirmación
    And los cambios realizados en memoria se descartan sin alterar la información de la grilla ni del servidor

    Examples:
      | accion_salida                     |
      | Clic en el botón de cierre en cruz ✕ |
      | Pulsación de la tecla Escape      |
      | Clic en el fondo exterior backdrop |

  @security @rbac @negative
  Scenario: Ocultamiento de la opción y bloqueo ante usuario sin permiso de edición
    Given un usuario que no cuenta con el permiso "Editar controladores" (ID: 118)
    When despliega el menú de acciones "⋮" de cualquier fila de la grilla
    Then la opción "Editar controlador" no se visualiza en el listado de opciones
    When el usuario intenta despachar directamente una solicitud de actualización a la API de controladores
    Then el backend bloquea la petición con código HTTP 403 Forbidden
    And emite el mensaje "No cuenta con los permisos necesarios para editar controladores." (MSG-SIT-ERR-146)

  @resilience @error_handling @negative
  Scenario: Preservación de datos en pantalla ante fallo de red o error de servidor
    Given el usuario con datos válidos hace clic en "Guardar" en el modal de edición
    When el servidor responde con un error HTTP 500 por caída de base de datos
    Then se despliega la notificación de error "Ocurrió un error al intentar actualizar el controlador. Por favor, intente nuevamente." (MSG-SIT-ERR-154)
    And la ventana modal permanece abierta conservando el texto ingresado
    And el botón "Guardar" se rehabilita permitiendo un reintento manual
```

---

## 9. Matriz de Trazabilidad de Evidencias Visuales

| Referencia Visual | Archivo Local | Descripción Funcional |
| :--- | :--- | :--- |
| **Referencia Visual 01** | [vista_listado_controladores.png](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-042/assets/vista_listado_controladores.png) | Pantalla general del submódulo `CONTROLADORES` dentro de `CELL INVENTORY`. Se visualiza la cabecera superior con breadcrumb, filtros por nombre, botón primario `CREAR CONTROLADOR`, y la grilla maestra conteniendo las columnas `Acción` (botón `⋮`) y `Nombre`, con totalizador `Total 181`. |
| **Referencia Visual 02** | [vista_listado_controladores_con_boton_acciones_desplegado.png](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-SIT-042/assets/vista_listado_controladores_con_boton_acciones_desplegado.png) | Menú popover desplegado al pulsar los tres puntos verticales (`⋮`) en la fila `BSC05HLV`, exhibiendo la opción interactiva `✏️ Editar controlador`. |

---

## 10. Firmas y Aprobaciones del Entregable

| Rol de Aprobación | Nombre / Responsable | Estado / Dictamen | Fecha |
| :--- | :--- | :---: | :---: |
| **Product Owner (Sites Inventory)** | Equipo de Producto Telco | Aprobado | 2026-11-03 |
| **Analista Funcional Senior** | Analista Funcional Integratel | Aprobado | 2026-11-03 |
| **Líder Técnico de Arquitectura** | Arquitecto de Software Cloud AWS | Aprobado | 2026-11-03 |
| **Líder de Aseguramiento de Calidad (QA)** | QA Lead Automatización Telco | Aprobado | 2026-11-03 |

