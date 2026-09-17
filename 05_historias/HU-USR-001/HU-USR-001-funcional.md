---
id: HU-USR-001
title: "Especificación Funcional: Bandeja DataTable de Usuarios, Búsqueda Multicriterio, Soft Delete y Descarga de Firma Digital"
domain: usuarios
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-USR-001 -- Especificación Funcional: Bandeja DataTable de Usuarios, Búsqueda Multicriterio, Soft Delete y Descarga de Firma Digital

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `usuarios` (Administración Central de Identidades y Seguridad)  
> **Módulo:** Registro y Gestión de Usuarios / Seguridad (`HL-134`)  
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

**Como** Administrador de Seguridad / Gestor Integratel  
**Quiero** Visualizar, filtrar de forma reactiva, paginar, alternar el estado operativo y exportar la nómina de usuarios del sistema, así como inspeccionar y descargar sus rúbricas digitales almacenadas  
**Para** Garantizar el control centralizado de identidades de todo el personal interno de Telefónica y de las Empresas Colaboradoras (EECC), manteniendo la integridad referencial histórica sin eliminación física de registros y asegurando la disponibilidad de firmas para certificaciones de obra.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
En la operación de infraestructura de telecomunicaciones (*Fija, Móvil y Sites Inventory*), cientos de ingenieros, gestores y supervisores tanto de Telefónica del Perú (TDP) como de Empresas Colaboradoras (EECC como Cobra, Comfica, Dominion) interactúan diariamente en la aprobación, registro y liquidación de obras.

Para mantener la gobernanza corporativa de accesos:
1. El Administrador de Seguridad requiere una bandeja centralizada, rápida y reactiva donde auditar la totalidad de usuarios registrados.
2. La búsqueda debe responder en tiempo real por coincidencia parcial de nombres, apellidos, DNI, nombre de usuario o contrata.
3. Se debe permitir conmutar el estado del usuario entre `ACTIVO` e `INACTIVO` mediante confirmación controlada (Soft Delete), garantizando que las obras previamente firmadas o autorizadas por el usuario no pierdan su trazabilidad histórica.
4. Es indispensable permitir la descarga segura de la rúbrica gráfica del usuario para auditorías de calidad en actas de liquidación.
5. Se debe proveer exportación inmediata en formatos estándar (CSV, Excel y PDF) para comités de seguridad de la información.

---

### 2.2 Solución funcional y matriz de controles de pantalla

#### Bloque A: Cabecera, Búsqueda y Herramientas de Exportación
| Control / Campo en Pantalla | Tipo de Control UI | ¿Obligatorio? | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Selector de Paginación** | Select dropdown | **Sí** | Opciones: `10`, `15`, `25`, `50`, `Todos`. Valor predeterminado: `15` registros por vista. |
| **Buscador General** | Input reactivo (filtro rápido) | No | Búsqueda incremental en tiempo real que filtra sobre: Nombres, Apellidos, DNI, Usuario y EECC. |
| **Botón Copiar** | Botón de acción con icono | No | Copia los registros filtrados en el portapapeles en formato de tabla para pegado en hojas de cálculo. |
| **Botón Imprimir** | Botón de acción con icono | No | Despliega la ventana de impresión del navegador formateada exclusivamente con la tabla visible. |
| **Botón Exportar CSV** | Botón de acción con icono | No | Descarga directa de archivo `.csv` codificado en UTF-8 con BOM. |
| **Botón Exportar Excel** | Botón de acción con icono | No | Descarga directa de libro `.xlsx` estructurado con cabeceras congeladas y estilos corporativos. |
| **Botón Exportar PDF** | Botón de acción con icono | No | Descarga de documento `.pdf` en orientación horizontal con paginación y sello de fecha/hora. |
| **Botón Nuevo Usuario** | Botón Primario de acción | No | Abre el modal de creación de identidad y datos generales (`HU-USR-003`). |

#### Bloque B: Grilla de Datos (DataTable) y Acciones por Registro
| Columna en Grilla | Tipo de Renderizado | Comportamiento Funcional |
| :--- | :--- | :--- |
| **ID** | Etiqueta numérica | Identificador secuencial único de la cuenta de usuario. |
| **USUARIO** | Texto en minúsculas | Nombre de cuenta de inicio de sesión (ej: `calvarado`, `jlopez_cobra`). |
| **NOMBRE** | Texto | Nombres de pila registrados del colaborador. |
| **APELLIDO PATERNO** | Texto | Primer apellido registrado. |
| **APELLIDO MATERNO** | Texto | Segundo apellido registrado. |
| **DNI / DOCUMENTO** | Texto numérico | Número de documento nacional de identidad o carnet de extranjería. |
| **EECC** | Badge / Texto organizativo | Nombre de la Empresa Colaboradora empleadora o `TELEFÓNICA DEL PERÚ`. |
| **ESTADO** | Badge semántico interactivo | Badge `ACTIVO` (verde esmeralda) o `INACTIVO` (rojo coral). Conmuta el estado tras confirmación modal. |
| **FIRMA** | Botón icono / Etiqueta | Si posee rúbrica registrada: muestra botón para descargar la imagen PNG/JPG. Si carece de rúbrica: texto atenuado *"Sin Firma"*. |
| **Acción: Editar** | Botón icono (Lápiz) | Abre modal de edición integral de datos (`HU-USR-003`). |
| **Acción: Cambiar Contraseña** | Botón icono (Llave) | Abre modal seguro de actualización y reseteo de credenciales (`HU-USR-002`). |
| **Acción: Desactivar / Activar** | Botón icono (Candado / Toggle) | Solicita confirmación (`MSG-CNF-001`) para alternar el acceso del usuario. |

---

### 2.3 Delimitación estricta de alcance

> 🚫 **FUERA DE ALCANCE PARA ESTA HISTORIA:**  
> - El formulario de registro o edición de datos de identidad del usuario pertenece a `HU-USR-003`.
> - El reseteo o cambio de clave por política de seguridad se especifica en `HU-USR-002`.
> - La configuración de perfiles y validación presupuestal de Fija se gestiona en `HU-USR-004`.
> - La parametrización de transporte y proyectos de Más Despliegue corresponde a `HU-USR-005`.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código Regla | Nombre de la Regla | Tipo / Severidad | Comportamiento Funcional | Mensaje Asociado |
| :--- | :--- | :---: | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo** | **Bloqueante** | Solo los usuarios con sesión activa y rol administrativo (`ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL`) acceden a la bandeja. | `MSG-ERR-001` |
| **`RN-GLO-006`** | **Estándar de Archivos y Límites de Descarga** | **Validación** | Las exportaciones deben generarse bajo codificación UTF-8 y formatos limpios sin corromper caracteres especiales (tildes, eñes). | `MSG-ERR-003` |
| **`RN-USR-005`** | **Repositorio y Descarga de Firma Digital** | **Validación** | La descarga de firma solo se activa si el usuario posee archivo rasterizado válido cargado. Si no existe rúbrica, la acción se bloquea en la interfaz. | `MSG-ERR-002` |
| **`RN-USR-009`** | **Principio de Inactivación Lógica (Soft Delete)** | **Transición** | Queda prohibida la eliminación física de usuarios para preservar la integridad de auditoría histórica en actas de obra. La desactivación revoca accesos de inmediato. | `MSG-SUC-001` |

### Catálogo Oficial de Mensajes
* **`MSG-SUC-001`:** *"El estado del usuario {username} ha sido actualizado correctamente a {nuevo_estado}."* (Notificación Toast verde).
* **`MSG-CNF-001`:** *"¿Está seguro de que desea {activar/desactivar} al usuario {username}? Esta acción impactará inmediatamente en sus permisos y sesiones activas."* (Modal de confirmación).
* **`MSG-ERR-001`:** *"No se pudo recuperar la lista de usuarios. Error de autorización o comunicación con el servicio de identidades."* (Banner de advertencia).
* **`MSG-ERR-002`:** *"El usuario seleccionado no cuenta con un archivo de firma registrado para descargar."* (Tooltip / Alerta preventiva).
* **`MSG-ERR-003`:** *"Ocurrió un error al procesar la exportación del archivo. Intente nuevamente filtrando un volumen menor de datos."* (Toast de error).

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    A(["🟢 Inicio: Administrador accede a Gestión de Usuarios"]) --> B["Sistema valida sesión activa y rol administrativo"]
    B --> C{"¿Sesión y rol válidos?"}
    C -- "No" --> D["Presenta error MSG-ERR-001 y redirige a login"]
    D --> E(["🔴 Fin: Acceso denegado"])
    C -- "Sí" --> F["Carga inicial de grilla con 15 registros por defecto"]
    
    F --> G{"Acción seleccionada por el Administrador"}
    
    G -- "Filtrar / Búsqueda rápida" --> H["Digita texto en buscador general"]
    H --> I["Filtrado reactivo en tiempo real sobre la tabla"]
    
    G -- "Exportar Reporte" --> J["Selecciona CSV, Excel o PDF"]
    J --> K["Genera y descarga archivo estructurado en navegador"]
    
    G -- "Descargar Firma" --> L{"¿Usuario posee rúbrica registrada?"}
    L -- "No" --> M["Muestra indicador 'Sin Firma' y bloquea acción"]
    L -- "Sí" --> N["Descarga directa de imagen de rúbrica"]
    
    G -- "Conmutar Estado" --> O["Presiona switch o botón de bloqueo"]
    O --> P["Despliega modal de confirmación MSG-CNF-001"]
    P --> Q{"¿Confirma cambio?"}
    Q -- "No" --> R["Cierra modal sin alterar el estado"]
    Q -- "Sí" --> S["Actualiza estado operativo a ACTIVO o INACTIVO"]
    S --> T["Muestra notificación de éxito MSG-SUC-001"]
    T --> U(["🟢 Fin: Operación completada con éxito"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

### Estado 1: Bandeja Principal de Usuarios con Búsqueda Reactiva
* **Cabecera:** Título *"Mantenimiento de Usuarios"*, selector de paginación a la izquierda (`15`), botones de exportación centrales (`Copiar`, `CSV`, `Excel`, `PDF`, `Imprimir`) y barra de búsqueda reactiva a la derecha.
* **Cuerpo de Tabla:**
  * Fila con usuario activo: Badge verde `ACTIVO`, botón púrpura `Descargar Firma`, iconos de acción azul (Editar) y naranja (Cambiar Contraseña).
  * Fila con usuario inactivo: Badge rojo `INACTIVO`, texto atenuado *"Sin Firma"*, icono de candado cerrado.
* **Pie de Grilla:** Indicador informativo *"Mostrando 1 a 15 de 248 registros"* y paginador numérico (`Anterior`, `1`, `2`, `3`, `...`, `17`, `Siguiente`).

### Estado 2: Modal de Confirmación de Desactivación (`MSG-CNF-001`)
* Ventana modal centrada con backdrop oscuro.
* Icono de advertencia ámbar / triángulo de precaución.
* Título: *"Confirmar Inactivación de Cuenta"*.
* Texto explicativo destacando el nombre de usuario y el impacto en sesiones activas.
* Acciones: Botón *"Cancelar"* (secundario neutro) y Botón *"Sí, Desactivar"* (primario rojo destructivo).

---

## 6. Posibles Escenarios Operativos

1. **Búsqueda por Contrata Específica:** El administrador escribe `"Comfica"` en el buscador rápido; la grilla reduce inmediatamente los resultados visibles a los colaboradores de dicha EECC sin recargar la página.
2. **Auditoría de Rúbricas Faltantes:** El gestor visualiza rápidamente qué supervisores tienen la etiqueta *"Sin Firma"* para requerirles la carga de su firma gráfica antes del inicio de certificación de obra.
3. **Desactivación Inmediata por Cese:** Un colaborador externo se desvincula de la contrata; el administrador localiza su DNI, desactiva su cuenta en 2 clics y el sistema inhabilita de inmediato su acceso a la plataforma.

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
# language: es
@dominio_usuarios @administracion_usuarios @HU-USR-001
Característica: Bandeja de Administración de Usuarios, Filtros Reactivos y Conmutación de Estado

  @smoke @happy_path
  Escenario: Carga inicial exitosa de la bandeja con paginación por defecto
    Dado que un usuario con rol "ROLE_ADMIN_SEGURIDAD" inicia sesión en la plataforma
    Cuando accede al módulo "Mantenimiento -> Gestión de Usuarios"
    Entonces el sistema presenta la grilla de usuarios con 15 registros visibles
    And muestra el total de registros en el pie de página
    And los controles de búsqueda, paginación y exportación están completamente habilitados

  @happy_path
  Escenario: Búsqueda reactiva por nombre de contrata o DNI
    Dado que el administrador se encuentra en la bandeja de usuarios
    Cuando escribe "45879632" en la caja de búsqueda reactiva
    Entonces la grilla se actualiza en tiempo real mostrando únicamente al usuario cuyo DNI coincide con "45879632"
    And resalta visualmente los datos coincidentes

  @happy_path
  Escenario: Inactivación lógica de usuario con confirmación de modal
    Dado que el usuario "calvarado" se encuentra en estado "ACTIVO"
    Cuando el administrador presiona el botón de desactivar usuario
    And confirma la acción en el modal de confirmación con mensaje "MSG-CNF-001"
    Entonces el sistema conmuta el estado del usuario a "INACTIVO"
    And actualiza el badge visual a color rojo
    And presenta la notificación de éxito "MSG-SUC-001"
    And el registro permanece visible en la grilla para fines de trazabilidad

  @validation
  Escenario: Restricción de descarga en usuario sin firma cargada
    Dado un usuario registrado que no cuenta con archivo de rúbrica en su perfil
    Cuando el administrador visualiza la fila correspondiente en la grilla
    Then el sistema muestra el texto "Sin Firma" deshabilitado para interacción
    And no emite ninguna petición de descarga hacia el almacenamiento

  @smoke @happy_path
  Escenario: Exportación completa de nómina a formato Excel
    Dado que la grilla contiene registros cargados
    When el administrador hace clic en el botón "Exportar Excel"
    Then el navegador inicia la descarga automática de un archivo ".xlsx"
    And el archivo descargado contiene la totalidad de columnas visibles estructuradas
```

---

## 8. Evidencias Visuales y Referencias As-Is

* **Referencia Visual Legacy:** Captura de la bandeja del sistema previo documentada en `assets/bandeja_gestion_usuarios.png`.
* **Mejoras To-Be Incorporadas:**
  - Inclusión de badge de color semántico para estado (`ACTIVO` verde, `INACTIVO` rojo).
  - Búsqueda reactiva instantánea en cliente con debouncing para alto rendimiento.
  - Indicador claro de disponibilidad de firma para prevenir errores en certificación de obras.

---

## 9. Dependencias Funcionales

* **Prerrequisito Funcional:** Ninguno (Esta historia conforma la base fundacional del módulo de identidades).
* **Historias Hijas / Posteriores:**
  - `HU-USR-002`: Gestión de Contraseñas y Reseteo Temporal.
  - `HU-USR-003`: Alta y Edición de Identidad de Usuario.
  - `HU-USR-004`: Parametrización de Permisos de Red Fija.
  - `HU-USR-005`: Parametrización de Permisos de Más Despliegue.

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

* **Definition of Ready (DoR):**
  - [x] Reglas de negocio catalogadas y validadas en `01_glosario/reglas_negocio/usuarios.md`.
  - [x] Matriz de campos y controles exhaustivamente detallada.
  - [x] Flujo Mermaid blindado sin errores de parseo léxico.
  - [x] Escenarios BDD Gherkin categorizados (@smoke, @happy_path, @validation).
* **Definition of Done (DoD):**
  - [ ] Interfaz de usuario implementada en Angular 17+ con estilos corporativos y responsive design.
  - [ ] Pruebas funcionales y de aceptación aprobadas por QA sin observaciones bloqueantes.
  - [ ] Pruebas de usabilidad en descargas de archivos y búsquedas reactivas validadas por Product Owner.
