---
id: HU-SIT-002
title: "Especificación Funcional: Ficha y Detalle Técnico de Sitio (Información Básica, Torre, Infraestructura y Actividades)"
domain: sites_inventory
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-SIT-002 -- Especificación Funcional: Ficha y Detalle Técnico de Sitio (Información Básica, Torre, Infraestructura y Actividades)

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `sites_inventory` (Gestión Centralizada de Infraestructura y Sitios)  
> **Módulo:** Códigos Únicos / Unique Codes (`/uniquecodes/{codigo_unico}`)  
> **Estado:** Listo para Refinamiento y Planificación de Sprint (DoR Cumplido)  
> **Última Actualización:** 2026-09-17  

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Solución funcional y matriz de controles de pantalla](#22-solución-funcional-y-matriz-de-controles-de-pantalla)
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

**Como** Gestor de Implementación / Gestor de Operaciones autenticado  
**Quiero** Acceder a la información técnica detallada de un sitio específico a partir de la grilla de Códigos Únicos mediante la opción "Ver Detalle", interactuando de forma reactiva entre sus pestañas de Información Básica, Torre, Propietario / Infraestructura y Actividades  
**Para** Auditar, validar y consultar los atributos maestros de la estación, los parámetros del soporte estructural y la bitácora histórica de intervenciones en modo solo lectura, garantizando la certeza de la información previa a la emisión de órdenes de trabajo o aprobaciones técnicas sin riesgo de alteración involuntaria.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
En las operaciones de despliegue, modernización y mantenimiento de la red de telecomunicaciones, los gestores de operaciones e ingenieros de campo necesitan inspeccionar de forma rápida y confiable la ficha técnica integral de una estación base celular (EBC) o nodo de red.

La información técnica consolidada permite:
- Verificar el estado administrativo y la condición física operativa del sitio.
- Comprobar las especificaciones de la torre instalada (tipo, altura, instalador y torrero asignado) para validar si soporta nuevo equipamiento radiante.
- Identificar la titularidad del predio, la propiedad del servicio y las condiciones contractuales del inmueble.
- Revisar el estado informativo de actividades del sitio y los expedientes documentales asociados según nivel de autorización.
- Salvaguardar la integridad de los datos maestros impidiendo modificaciones no autorizadas en vistas de inspección.

### 2.2 Solución funcional y matriz de controles de pantalla

La interfaz se divide en cuatro áreas temáticas organizadas en pestañas horizontales:

#### Pestaña 1: Información Básica (Activa por defecto)
Agrupa los datos de identificación, clasificación y ubicación geográfica del sitio:

| Campo / Control | Tipo de Control | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Código Único** | Texto identificador | Código maestro del sitio (ej: `AR00863`). Solo lectura. |
| **Nombre Estación** | Texto descriptivo | Nombre formal de la estación (ej: `OCONA_REEM`). Solo lectura. |
| **Estado Global** | Indicador de estado | Situación administrativa: `ACTIVO`, `INACTIVO` o `SUSPENDIDO`. |
| **Operatividad Global** | Indicador de estado | Condición técnica: `OPERATIVO` o `INOPERATIVO`. |
| **Tipo de Estación** | Texto | Clasificación estructural (ej: `EBC`, `NODO`, `REPETIDOR`). |
| **Estado Req. Alta** | Indicador de estado | Situación del requerimiento de origen (ej: `finalizado-implementacion`). |
| **Departamento** | Texto | Departamento geográfico del predio (ej: `AREQUIPA`). |
| **Provincia** | Texto | Provincia política (ej: `CAMANA`). |
| **Distrito** | Texto | Distrito municipal (ej: `OCONA`). |
| **Dirección / Predio** | Texto | Dirección física declarada de la estación. |
| **Coordenadas (Lat/Lon)** | Numérico decimal | Latitud y longitud en formato geográfico estándar WGS84. |
| **Fecha P.E.S.** | Fecha | Fecha de Puesta en Servicio del sitio (o sin fecha si no aplica). |
| **Fecha Tráfico** | Fecha | Fecha de inicio de transmisión de tráfico celular. |
| **Condición de Renta** | Texto | Modalidad de arrendamiento (ej: `Predio Arrendado`, `Vía Pública`). |
| **Disolución Contractual** | Texto | Situación del contrato o motivo de disolución si existiera. |

#### Pestaña 2: Torre (Soporte Estructural)
Muestra los parámetros mecánicos y de ingeniería del soporte:

| Atributo / Control | Tipo de Control | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Tipo de Torre** | Texto | Tipología de la estructura (ej: `Autosoportada`, `Monopolo`, `Mástil`, `Rooftop`). |
| **Altura de la Torre** | Numérico con unidad | Altura total de la estructura expresada en metros (ej: `30.00 m`). |
| **Titularidad Estructural** | Texto | Propietario de la torre (ej: `Propiedad Integratel`, `Torrera Tercero`). |
| **Instalador de la Torre** | Texto | Razón social de la contrata ejecutora del montaje. |
| **Torrero Responsable** | Texto | Identificador del torrero oficial homologado a cargo. |
| **Fecha de Instalación** | Fecha | Fecha de culminación del montaje estructural. |

#### Pestaña 3: Propietario / Infraestructura
Detalla la titularidad del predio y los servicios provistos:

| Atributo / Control | Tipo de Control | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Propietario del Servicio** | Texto | Empresa operadora del servicio de telecomunicaciones (ej: `TDP`). |
| **Propietario de Infraestructura** | Texto | Titular de los activos civiles y soporte (ej: `INTEGRATEL`). |
| **Instalación en Vía Pública** | Indicador afirmativo/negativo | Señala si el sitio se sitúa en espacio público o en predio privado. |
| **Suministro de Energía** | Bloque informativo | Estado de acometida eléctrica (Comercial AC / Grupo electrógeno DC). |

#### Pestaña 4: Actividades (Registro de Actividades y Documentos)
Estructurada en dos contenedores conforme a la evidencia As-Is (`HU-SIT-002-ref05`):

| Bloque / Control | Tipo de Control | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Registro de actividades** | Contenedor informativo | Área de solo lectura sin grilla tabular de datos. Despliega el estado vacío `"Sin datos registrados."` (`MSG-SIT-INF-003`) cuando no existen intervenciones históricas vinculadas al sitio. |
| **Documentos** | Contenedor documental | Muestra el repositorio documental asociado al sitio, gobernado por la capacidad RBAC `Ver Documentos`. Si el usuario no cuenta con dicho permiso, restringe el acceso y despliega `"Usted no tiene permisos para ver esta sección"` (`MSG-SIT-WRN-001`). |

### 2.3 Delimitación estricta de alcance
- **Dentro de alcance:** Consulta detallada de datos maestros, navegación reactiva entre las 4 pestañas, control de acceso por perfil y empresa contratista, visualización del estado de actividades y expedientes documentales según permisos RBAC, y botón de retorno al listado general.
- **Fuera de alcance:** Modificación, guardado o edición de datos en pantalla (es un visor de solo lectura); creación o alta de nuevos sitios; asignación o modificación de códigos únicos; inserción manual de nuevas actividades desde esta vista; y tramitación de expedientes de baja o desmontaje.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código Regla | Nombre de la Regla | Tipo | Comportamiento en esta Historia | Mensaje Asociado |
| :--- | :--- | :--- | :--- | :--- |
| `RN-SIT-005` | Permisos de Acceso, Segregación y Confidencialidad por Empresa | Seguridad / Acceso | Los gestores corporativos pueden inspeccionar cualquier sitio. Los contratistas y empresas colaboradoras solo pueden consultar sitios de su empresa titular. | `MSG-ERR-001` |
| `RN-SIT-009` | Validación de Existencia de Código Único en Consulta | Integridad / Bloqueante | Si el código solicitado en la URL no existe en el inventario o está eliminado definitivamente, el sistema bloquea la carga e informa el error. | `MSG-SIT-ERR-004` |
| `RN-SIT-024` | Navegación Reactiva y Persistencia de Contexto por Pestañas | Interfaz / Estado | El cambio entre pestañas se realiza en memoria sin recargar la página completa, conservando el contexto del sitio activo. | `MSG-SIT-INF-004` |
| `RN-SIT-025` | Auditoría de Acceso y Consulta de Ficha Técnica | Auditoría / Gobernanza | Cada consulta a la ficha técnica registra traza en la bitácora con identificador de usuario, código de sitio y marca temporal. | `MSG-SIT-INF-001` |
| `RN-SIT-026` | Autorización de Sección Documental en Pestaña Actividades | Seguridad / Control Documental | La sección 'Documentos' en la pestaña Actividades requiere la capacidad RBAC `Ver Documentos`. Si no la posee, se restringe la visualización y se muestra el mensaje de permisos. | `MSG-SIT-WRN-001` |

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    Start(["🟢 Inicio: Operador en Grilla de Sitios"]) --> ActionClick["Seleccionar menú de acciones en fila de sitio"]
    ActionClick --> ClickDetail["Hacer clic en 'Ver Detalle'"]
    ClickDetail --> RouteCheck{"¿Existe Código Único en Inventario?"}
    
    RouteCheck -- "No" --> Show404["Mostrar alerta MSG-SIT-ERR-004: Sitio no existe"]
    Show404 --> BtnBack["Presionar 'Volver al listado'"]
    BtnBack --> GridReturn(["🔴 Retorno a Grilla General"])
    
    RouteCheck -- "Sí" --> CheckPerms{"¿Usuario autorizado según RN-SIT-005?"}
    CheckPerms -- "No" --> Show403["Mostrar alerta MSG-ERR-001: Acceso no autorizado"]
    Show403 --> GridReturn
    
    CheckPerms -- "Sí" --> LoadData["Cargar datos agregados del sitio en memoria"]
    LoadData --> AuditLog["Registrar evento de auditoría de consulta RN-SIT-025"]
    AuditLog --> ShowTab1["Desplegar Pestaña 'Información Básica' por defecto"]
    
    ShowTab1 --> UserNav{"¿El operador selecciona otra pestaña?"}
    UserNav -- "Pestaña Torre" --> ShowTab2["Mostrar especificaciones estructurales"]
    UserNav -- "Pestaña Propietario" --> ShowTab3["Mostrar datos de predio y titularidad"]
    UserNav -- "Pestaña Actividades" --> ShowTab4["Mostrar Registro de actividades y evaluar permisos en Documentos"]
    UserNav -- "Volver" --> GridReturn
    
    ShowTab2 --> UserNav
    ShowTab3 --> UserNav
    ShowTab4 --> UserNav
```

---

## 5. Prototipos y Estados Visuales (To-Be)

### 5.1 Disposición General de la Ficha
- **Cabecera de Ficha:** Muestra la ruta de navegación (breadcrumb: `Sitios > Detalle > AR00863`), el Código Único en formato destacado, el Nombre de la Estación y dos indicadores de estado (`ACTIVO` y `OPERATIVO`). Dispone del botón de navegación "Volver al Listado".
- **Barra de Pestañas:** Cuatro selectores horizontales reactivos: `Información Básica`, `Torre`, `Propietario / Infraestructura`, `Actividades`.
- **Cuerpo de Contenido:** Área dinámica que intercambia las secciones de datos sin recargar la cabecera ni la página.
- **Estado de Carga:** Indicador de actividad mientras se obtienen los datos de la estación.
- **Estado Pestaña Actividades:** Muestra "Sin datos registrados." en el contenedor de actividades y valida la capacidad "Ver Documentos" en el contenedor de documentos (mostrando "Usted no tiene permisos para ver esta sección" ante carencia de permisos).

---

## 6. Posibles Escenarios Operativos

- **Escenario 1 (Consulta estándar por Gestor Interno):** El gestor consulta un sitio operativo nacional. Accede fluidamente a las 4 pestañas para revisar la altura de la torre y las últimas órdenes de trabajo preventivas.
- **Escenario 2 (Consulta por Empresa Colaboradora):** El contratista busca un sitio asignado a su gestión. Visualiza exitosamente las características estructurales para preparar una visita técnica de campo.
- **Escenario 3 (Intento de acceso con URL manipulada):** Un usuario introduce en la barra de direcciones un código de sitio inexistente o erróneo. El sistema presenta la vista amigable de código no encontrado y le permite regresar al listado.
- **Escenario 4 (Consulta de Pestaña Actividades sin permisos documentales):** Un operador ingresa a la pestaña Actividades. Observa el mensaje informativo "Sin datos registrados." en el bloque de actividades y la advertencia "Usted no tiene permisos para ver esta sección" en el bloque de documentos al no poseer el permiso `Ver Documentos`.

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
@HU-SIT-002 @smoke @happy_path
Escenario: Consulta exitosa de la ficha técnica desde el listado general
  Dado que el usuario autenticado cuenta con rol de consulta sobre el inventario de sitios
  Cuando selecciona la opción "Ver Detalle" en la fila del sitio "AR00863"
  Entonces el sistema presenta la ficha técnica del sitio en la ruta "/uniquecodes/AR00863"
  Y despliega la pestaña "Información Básica" activa por defecto
  Y muestra en modo solo lectura el Código Único "AR00863", Nombre Estación "OCONA_REEM", Estado Global "ACTIVO" y Operatividad "OPERATIVO"

@HU-SIT-002 @tabs @reactivity
Escenario: Transición reactiva entre pestañas de detalle técnico
  Dado que el usuario se encuentra visualizando la ficha técnica del sitio "AR00863"
  Cuando hace clic sobre la pestaña "Torre"
  Entonces el sistema presenta los datos estructurales del soporte sin recargar la página
  Y muestra Tipo de Torre "Autosoportada", Altura "30.00 m" y Titularidad "Propiedad Integratel"
  Cuando hace clic sobre la pestaña "Propietario"
  Entonces visualiza al Propietario del Servicio "TDP" y Propietario de Infraestructura "INTEGRATEL"
  Cuando hace clic sobre la pestaña "Actividades"
  Entonces se despliega el contenedor "Registro de actividades" mostrando "Sin datos registrados."
  Y el contenedor "Documentos" evalúa los permisos del operador sin recargar la página

@HU-SIT-002 @security @documentos
Escenario: Restricción de acceso a sección Documentos en Pestaña Actividades
  Dado que el usuario autenticado no posee la capacidad "Ver Documentos"
  Cuando accede a la pestaña "Actividades" de la ficha técnica
  Entonces el contenedor "Registro de actividades" muestra "Sin datos registrados."
  Y el contenedor "Documentos" presenta el mensaje "Usted no tiene permisos para ver esta sección"

@HU-SIT-002 @negative @not_found
Escenario: Manejo de código de sitio no registrado
  Dado que el usuario autenticado navega directamente a la dirección "/uniquecodes/COD_INEXISTENTE"
  Cuando el sistema valida que el código no corresponde a ningún sitio del inventario
  Entonces la pantalla presenta el mensaje de error "El sitio con Código Único COD_INEXISTENTE no existe o no se encuentra disponible en el inventario."
  Y proporciona un botón para retornar a la grilla general de Códigos Únicos

@HU-SIT-002 @security @segregation
Escenario: Bloqueo de acceso por segregación empresarial
  Dado que un usuario externo de una contrata colaboradora inicia sesión
  Cuando intenta consultar un sitio cuya infraestructura no pertenece a su empresa
  Entonces el sistema deniega el acceso a la ficha técnica
  Y presenta la notificación de permisos insuficientes
```

---

## 8. Evidencias Visuales y Referencias As-Is

- **Referencia 01 (Punto de Entrada):** Menú contextual de opciones sobre la grilla general de Códigos Únicos (`assets/HU-SIT-002-ref01-grilla-accion-ver-detalle.png`).
- **Referencia 02 (Información Básica):** Ficha técnica con vista de datos maestros de estación y coordenadas (`assets/HU-SIT-002-ref02-detalle-informacion-basica.png`).
- **Referencia 03 (Torre):** Vista de atributos de soporte estructural, altura y montador (`assets/HU-SIT-002-ref03-detalle-tab-torre.png`).
- **Referencia 04 (Propietario):** Vista de titularidad de predio e infraestructura (`assets/HU-SIT-002-ref04-detalle-tab-propietario.png`).
- **Referencia 05 (Actividades):** Vista de pestaña Actividades con bloque "Registro de actividades" ("Sin datos registrados.") y bloque "Documentos" ("Usted no tiene permisos para ver esta sección") (`assets/HU-SIT-002-ref05-detalle-tab-actividades.png`).

---

## 9. Dependencias Funcionales

- **Dependencia Upstream:** `HU-SIT-001` (Listado y Consulta de Códigos Únicos).
- **Dependencia Transversal:** Dominio `usuarios` para la identificación del perfil y pertenencia empresarial del operador.
- **Habilitador para Historias Downstream:** Provee el visor técnico de referencia para las historias de Búsqueda y Saneamiento, Desmontaje NR y Reubicación R.

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

- [x] Historias de usuario redactadas en lenguaje de negocio sin mención de entidades de base de datos ni sintaxis SQL.
- [x] Reglas de negocio catalogadas y vinculadas al SSOT oficial (`RN-SIT-005`, `RN-SIT-009`, `RN-SIT-024`, `RN-SIT-025`).
- [x] Diagrama de flujo de proceso modelado en Mermaid nativo conforme a sintaxis poka-yoke.
- [x] Criterios de aceptación estructurados en formato Gherkin BDD cubriendo caminos felices y escenarios de error.
- [x] Delimitación estricta de alcance documentando exclusiones expresas.
