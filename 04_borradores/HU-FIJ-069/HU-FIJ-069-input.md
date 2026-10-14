---
id: "HU-FIJ-069"
title: "Gestión Integral de Cuentas de Usuario, Asignación de Roles Cross-Domain y Credenciales"
epic: "HL-134"
domain: "fija"
bounded_context: "hublean"
parent_flow: "SUBFLUJO-HUB-010-01"
flow_origin_path: "02_contexto/flujos/fija/hublean/administracion_usuarios/subflujo_01_gestion_usuarios_fija.md"
parent_epic: "HL-134"
prerequisites:
  - "Usuario autenticado con rol y permisos de Administrador de Sistema y Gestión de Usuarios en HubLean"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-USR-001"
  - "RN-USR-002"
  - "RN-USR-003"
  - "RN-USR-005"
  - "RN-USR-006"
  - "RN-USR-007"
  - "RN-USR-008"
legacy_reference:
  route: "getAdmUsuario#v-pills-home"
  permission_db_id: 431
  endpoint: "/cf_hublean_mantenimiento/C_adm_usuario"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-069`  
> **Flujo Origen:** `SUBFLUJO-HUB-010-01` (`02_contexto/flujos/fija/hublean/administracion_usuarios/subflujo_01_gestion_usuarios_fija.md`)  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-069` (✅ Entregado)
* **Título de la Historia:** Gestión Integral de Cuentas de Usuario, Asignación de Roles Cross-Domain y Credenciales (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Mantenimiento / Administración de Usuarios y Perfiles (Pestaña Adm. Usuario) (✅ Entregado)
* **Rol de Usuario (Como):** Administrador de Sistema / Roles RBAC (Perfil oficial SSOT: `ROLE_ADMINISTRADOR`, `ROLE_SEGURIDAD`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Visualizar el catálogo maestro de usuarios en una grilla paginada con herramientas de exportación (PDF, Excel, CSV, Impresión) y búsqueda reactiva; registrar nuevos usuarios mediante un formulario modal categorizado en tres sub-pestañas (Datos Personales, Configuración Red Fija y Configuración +Despliegue); cargar su trazo de firma digitalizada; modificar datos existentes; restablecer contraseñas con mecanismo rápido de asignación de DNI; y conmutar el estado de cuenta (Activo/Inactivo) mediante diálogo de confirmación obligatorio (✅ Entregado)
* **Valor / Beneficio (Para):** Centralizar la gobernanza de identidades y accesos del personal interno (TDP, Integratel) y contratas (Empresas Colaboradoras / EECC) bajo el principio de menor privilegio, asegurando la no duplicidad de cuentas, la consistencia de autorizaciones presupuestales y la disponibilidad de firmas para la certificación documental de obras en Red Fija y +Despliegue (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * `ROLE_ADMINISTRADOR`: Control total sobre creación, edición, reseteo de claves y activación/desactivación.
  * `ROLE_SEGURIDAD`: Administración de credenciales y asignación de perfiles RBAC.
  * `ROLE_AUDITORIA`: Acceso de solo lectura para consulta de cuentas, detalle de usuarios y exportación de reportes.
* **Contrato de Seguridad OAuth2:**
  * **Scope de Lectura y Exportación:** `fija:usuarios:read`
  * **Scope de Mutación Transaccional (Alta / Edición / Claves):** `fija:usuarios:write`
  * **Scope de Conmutación de Estado (Activar / Desactivar):** `fija:usuarios:state`
  * **Scope Jerárquico Integral:** `fija:usuarios:manage`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:dominio == "FIJA"` o `custom:segmento == "TRANSVERSAL"`
    * `custom:security_clearance >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  * La visibilidad de la pestaña "Adm. Usuario", del botón `btnAgregarUsuario` (`+ Add`) y de los controles transaccionales de fila (`icnEditarUsuario`, `icnRestablecerClave`, `icnConmutarEstado`) se restringe mediante la directiva estructural:  
    `*hasPermission="['fija:usuarios:manage', 'fija:usuarios:write']"`.
  * Si el usuario autenticado solo posee `fija:usuarios:read` (Auditoría), los controles de acción por fila se renderizan deshabilitados o en modo solo consulta, permitiendo únicamente visualizar el trazo de firma y descargar reportes.
* **Comportamiento en Backend (Spring Boot 3):**
  * Los endpoints están protegidos mediante anotaciones de seguridad por método:
    * `@PreAuthorize("hasAuthority('SCOPE_fija:usuarios:read')")` en operaciones de consulta (`GET /api/v1/usuarios`, `GET /api/v1/usuarios/{id}`, `GET /api/v1/usuarios/exportar/*`).
    * `@PreAuthorize("hasAuthority('SCOPE_fija:usuarios:write') and hasAnyRole('ADMINISTRADOR', 'SEGURIDAD')")` en operaciones de mutación (`POST /api/v1/usuarios`, `PUT /api/v1/usuarios/{id}`, `POST /api/v1/usuarios/{id}/password-reset`).
    * `@PreAuthorize("hasAuthority('SCOPE_fija:usuarios:state') and hasRole('ADMINISTRADOR')")` en cambio de estado (`PATCH /api/v1/usuarios/{id}/estado`).
  * Respuestas estándar: `401 Unauthorized` ante token ausente o expirado, y `403 Forbidden` ante carencia de roles o scopes requeridos.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:**  
  La ejecución y certificación de obras de telecomunicaciones en Red Fija y +Despliegue involucra a múltiples actores (TDP, Integratel y contratas colaboradoras). La consola de Administración de Usuarios centraliza la gestión de identidades, evitando la duplicidad de cuentas físicas por DNI o login, parametrizando los proyectos y jefaturas donde el usuario puede validar presupuestos, y custodiando la imagen de su firma manuscrita para su estampado automático en actas técnicas de certificación (✅ Entregado).
* **Paso previo en la operación:**  
  El Administrador accede al menú principal de HubLean, selecciona el módulo "Mantenimiento" y hace clic en la opción "Administración de Usuarios y Perfiles" (`getAdmUsuario`), cargando automáticamente la pestaña activa "Adm. Usuario" (`#v-pills-home`) (✅ Entregado).
* **Paso posterior en la operación:**  
  Una vez persistida o actualizada la cuenta de usuario, el colaborador queda habilitado para ingresar con sus credenciales, recibiendo una notificación por correo electrónico. Sus configuraciones de validación y firma se consumen en los flujos downstream de liquidación y certificación de obras. Cada modificación genera una traza inmutable en el log de auditoría (✅ Entregado).
* **Premisas de Estado:**  
  * La cuenta del operador administrador debe encontrarse activa y con token JWT vigente.
  * Los catálogos maestros de Empresas Colaboradoras (EECC), Perfiles RBAC (Fija y +Despliegue), Proyectos, Jefaturas Territoriales y Subproyectos deben encontrarse activos en el sistema.
  * Para la creación de usuarios nuevos, el DNI y el login ingresados no deben existir previamente en el repositorio central de usuarios (`RN-GLO-001`, `RN-USR-001`) (✅ Entregado).
* 🚫 **Fuera de Alcance:**  
  * La definición, creación y asignación granular de permisos a nuevos perfiles RBAC (gobernada en el Sub-Flujo 02 / `HU-FIJ-070`).
  * La consulta visual y auditoría del log histórico de movimientos (gobernada en el Sub-Flujo 03 / `HU-FIJ-071`).
  * Las matrices comparativas de perfiles por usuario y permisos por perfil (gobernadas en el Sub-Flujo 04 / `HU-FIJ-072`).
  * La galería fotográfica consolidada de firmas digitales (gobernada en el Sub-Flujo 05 / `HU-FIJ-073`).
  * La ejecución material de la firma de actas de certificación dentro de los expedientes de obra (gobernada en los flujos de certificación de obra) (✅ Entregado).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `rdo`, `tbl`, `mdl`, `tab`, `pnl`, `dtp`, `fup`, `spn`, `tgl`, `icn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlCabeceraUsuarios` | Panel Contenedor | **Sí** | Agrupa herramientas superiores de reporte y acción global. | Renderiza layout responsivo con flexbox/grid. | ✅ Entregado |
| `btnExportarPdf` | Botón de Acción | No | Dispara la exportación de usuarios a PDF (`onClick`). | Muestra spinner de progreso; descarga directa de archivo. | ✅ Entregado |
| `btnExportarExcel` | Botón de Acción | No | Exporta la grilla de usuarios a hoja `.xlsx` (`onClick`). | Genera dataset en backend y gatilla descarga en navegador. | ✅ Entregado |
| `btnExportarCsv` | Botón de Acción | No | Descarga el archivo plano delimitado por comas (`onClick`). | Serializa campos visibles y genera archivo `.csv`. | ✅ Entregado |
| `btnImprimirDirectorio` | Botón de Acción | No | Lanza la vista optimizada de impresión (`onClick`). | Ejecuta `window.print()` con estilos `@media print`. | ✅ Entregado |
| `btnAgregarUsuario` | Botón Primario (`+ Add`) | **Sí** | Despliega modal de alta de usuario en blanco (`onClick`). | Limpia FormGroups reactivos, inicializa en tab 1 y abre `#mdlRegistroUsuario`. | ✅ Entregado |
| `txtBuscarUsuario` | Cuadro de Búsqueda | No | Filtro reactivo en tiempo real sobre la grilla (`onInput`). | Aplica debounce de 300ms y filtra columnas de la tabla. | ✅ Entregado |
| `tblDirectorioUsuarios` | Grilla DataTable | **Sí** | Presenta listado paginado de usuarios con ordenamiento. | Soporta ordenamiento por columnas, paginación (10, 25, 50) y estado visual reactivo. | ✅ Entregado |
| `lblNroFila` | Etiqueta de Texto | **Sí** | Muestra el correlativo secuencial de la fila. | Renderiza el índice autoincremental de la grilla. | ✅ Entregado |
| `lblUsuarioLogin` | Etiqueta de Texto | **Sí** | Muestra el identificador alfanumérico de acceso. | Texto sanitizado en minúsculas. | ✅ Entregado |
| `lblNombreUsuario` | Etiqueta de Texto | **Sí** | Visualiza los nombres del colaborador. | Texto en formato título o mayúsculas. | ✅ Entregado |
| `lblApellidoPaterno` | Etiqueta de Texto | **Sí** | Visualiza el primer apellido del usuario. | Texto alfabético. | ✅ Entregado |
| `lblApellidoMaterno` | Etiqueta de Texto | **Sí** | Visualiza el segundo apellido del usuario. | Texto alfabético. | ✅ Entregado |
| `lblDocumentoIdentidad` | Etiqueta de Texto | **Sí** | Muestra el tipo y número de documento (DNI/CE). | Formato: `DNI - 12345678` o `CE - 001234567`. | ✅ Entregado |
| `bdgEstadoUsuario` | Badge Destacado | **Sí** | Indica la condición operativa de la cuenta. | Verde (`ACTIVO`) o Gris/Rojo (`INACTIVO`). | ✅ Entregado |
| `lblEmpresaColaboradora` | Etiqueta de Texto | **Sí** | Muestra la razón social de la EECC o `TDP`. | Razón social homologada de la entidad asignada. | ✅ Entregado |
| `icnVerFirma` | Icono Interactivo | No | Abre visor modal para inspeccionar trazo (`onClick`). | Abre `mdlVisorFirma` con renderizado de imagen y botón de descarga. | ✅ Entregado |
| `icnEditarUsuario` | Icono Interactivo | **Sí** | Recupera datos y abre modal de edición (`onClick`). | Invoca endpoint de detalle, hidrata formularios reactivos y abre modal. | ✅ Entregado |
| `icnRestablecerClave` | Icono Interactivo | **Sí** | Abre modal de reseteo de contraseña (`onClick`). | Asigna el ID de usuario activo y abre `mdlCambioPassword`. | ✅ Entregado |
| `icnConmutarEstado` | Icono Interactivo | **Sí** | Inicia el flujo de activación o inactivación (`onClick`). | Abre el diálogo de confirmación emergente `dlgConfirmarCambioEstado`. | ✅ Entregado |
| `mdlRegistroUsuario` | Ventana Modal | **Sí** | Contenedor dialog para alta y edición de cuentas. | Bloqueo de backdrop, cierre con tecla ESC y scroll interno. | ✅ Entregado |
| `tabContenedorUsuario` | Contenedor Pestañas | **Sí** | Organiza el formulario en 3 sub-pestañas temáticas. | Componente `mat-tab-group` con validación de paso y estado de formularios. | ✅ Entregado |
| `cboTipoDocumento` | Selector Desplegable | **Sí** | Define tipo de documento: `DNI` o `Carnet de Extranjería`. | Alterna validadores reactivos del campo `txtNumeroDocumento`. | ✅ Entregado |
| `txtNumeroDocumento` | Cuadro de Texto | **Sí** | Captura el número de documento de identidad (`onInput`). | Valida regex: exactly 8 dígitos numéricos para DNI (`RN-USR-001`) o 9-12 alfanumérico para CE. | ✅ Entregado |
| `txtNombres` | Cuadro de Texto | **Sí** | Captura los nombres completos del colaborador (`onInput`). | Validación obligatoria, mínimo 2 caracteres, solo letras y espacios. | ✅ Entregado |
| `txtApellidoPaterno` | Cuadro de Texto | **Sí** | Captura el apellido paterno del usuario (`onInput`). | Campo obligatorio, solo texto alfabético. | ✅ Entregado |
| `txtApellidoMaterno` | Cuadro de Texto | **Sí** | Captura el apellido materno del usuario (`onInput`). | Campo obligatorio, solo texto alfabético. | ✅ Entregado |
| `cboEmpresaColaboradora` | Selector Desplegable | **Sí** | Asigna la Empresa Colaboradora o `TDP` (`onChange`). | Carga asíncrona de EECCs activas; asignación única (`RN-USR-006`). | ✅ Entregado |
| `txtNumeroCelular` | Cuadro de Texto | No | Captura teléfono móvil de contacto (`onInput`). | Validación opcional: numérico de 9 dígitos iniciando en 9. | ✅ Entregado |
| `txtCorreoElectronico` | Cuadro de Texto | **Sí** | Captura email corporativo del usuario (`onInput`). | Validación estricta formato RFC 5322 (`RN-USR-004`). | ✅ Entregado |
| `fupFirmaDigital` | Cargador de Archivos | **Sí** (en alta) | Selector de archivo gráfico de firma manuscrita (`onChange`). | Valida extensiones `.png`, `.jpg`, `.jpeg` y tamaño máximo 2 MB (`RN-USR-005`). | ✅ Entregado |
| `lblPrevisualizacionFirma` | Contenedor Imagen | No | Renderiza miniatura del archivo de firma adjunto. | Muestra vista previa en base64 de la firma seleccionada. | ✅ Entregado |
| `cboPerfilFija` | Select2 Múltiple | **Sí** | Asigna perfiles RBAC para el dominio Red Fija (`onChange`). | Selección múltiple de perfiles con búsqueda reactiva de roles Fija. | ✅ Entregado |
| `cboProyectoValidacion` | Select2 Múltiple | No | Parametriza proyectos habilitados para validación de obra. | Catálogo de proyectos activos del dominio Fija (`RN-USR-007`). | ✅ Entregado |
| `cboJefaturaValidacion` | Select2 Múltiple | No | Asigna jefaturas territoriales de supervisión (`onChange`). | Catálogo oficial de las 17 jefaturas territoriales a nivel nacional. | ✅ Entregado |
| `cboNivelValidacion` | Selector Desplegable | No | Define nivel jerárquico de control presupuestal. | Opciones: `Ninguno`, `Nivel 1` (Revisión) o `Nivel 2` (Aprobación) (`RN-USR-007`). | ✅ Entregado |
| `cboRolFirmaDigital` | Selector Desplegable | No | Asigna rol institucional para firma de actas de obra. | Opciones: `Gerente`, `Jefe TDP`, `Empresa Colaboradora`, `Supervisor` (`RN-USR-008`). | ✅ Entregado |
| `cboSubproyectoFirma` | Select2 Múltiple | No | Habilita subproyectos en los que el usuario puede firmar. | Filtrado reactivo de subproyectos de Fija autorizados. | ✅ Entregado |
| `cboPerfilMasDespliegue` | Select2 Múltiple | No | Asigna perfiles RBAC para el dominio +Despliegue. | Catálogo de perfiles específicos de +Despliegue. | ✅ Entregado |
| `cboRolMasDespliegue` | Selector Desplegable | No | Asigna rol funcional para operaciones de +Despliegue. | Catálogo de roles operativos de despliegue móvil. | ✅ Entregado |
| `cboSubproyectoMasDesp` | Select2 Múltiple | No | Asigna subproyectos de despliegue asignados. | Lista de subproyectos de +Despliegue activos. | ✅ Entregado |
| `cboEmpresaColabMasDesp` | Selector Desplegable | No | Contrata específica para actividades de +Despliegue. | Restringido por la EECC unitaria asignada al usuario (`RN-USR-006`). | ✅ Entregado |
| `btnGuardarUsuario` | Botón Primario | **Sí** | Ejecuta la persistencia transaccional del usuario (`onClick`). | Valida validez de los FormGroups en todas las sub-pestañas; emite spinner. | ✅ Entregado |
| `btnCancelarUsuario` | Botón Secundario | **Sí** | Descarta cambios y cierra el modal (`onClick`). | Cierra `#mdlRegistroUsuario` sin aplicar mutaciones. | ✅ Entregado |
| `spnGuardandoUsuario` | Spinner de Progreso | No | Feedback visual durante la persistencia en backend. | Se activa en tiempo de espera de respuesta HTTP. | ✅ Entregado |
| `mdlCambioPassword` | Ventana Modal | **Sí** | Diálogo emergente para reseteo de contraseña de cuenta. | Modal enfocado con tecla de escape y autofocus en input password. | ✅ Entregado |
| `txtNuevaContrasena` | Cuadro de Contraseña | **Sí** | Captura la nueva clave de acceso (`onInput`). | Tipo password con máscara; valida complejidad (`RN-USR-002`). | ✅ Entregado |
| `txtConfirmarContrasena` | Cuadro de Contraseña | **Sí** | Reingreso de la clave para comprobación (`onInput`). | Validación reactiva de coincidencia idéntica con `txtNuevaContrasena`. | ✅ Entregado |
| `btnAutocompletarDni` | Botón de Acción Rápida | No | Autocompleta ambas contraseñas con el DNI del usuario (`onClick`). | Asigna el número de documento en ambos campos y activa flag `mustChangePassword` (`RN-USR-003`). | ✅ Entregado |
| `btnAceptarPassword` | Botón Primario | **Sí** | Persiste la nueva credencial hasheada en backend (`onClick`). | Valida igualdad de claves y envía hash seguro; emite toast de éxito. | ✅ Entregado |
| `btnCancelarPassword` | Botón Secundario | **Sí** | Cierra el diálogo de contraseña sin cambios (`onClick`). | Cierra `#mdlCambioPassword` e inicializa los campos en blanco. | ✅ Entregado |
| `dlgConfirmarCambioEstado` | Diálogo Emergente | **Sí** | Modal de confirmación binaria para activar/inactivar. | Muestra mensaje `"¿Está seguro de desactivar/activar este usuario?"`. | ✅ Entregado |
| `btnConfirmarEstado` | Botón Primario ("SÍ") | **Sí** | Confirma la conmutación de estado en backend (`onClick`). | Ejecuta petición PATCH, conmuta `flg_estado` (1/0) y actualiza la fila. | ✅ Entregado |
| `btnCancelarEstado` | Botón Secundario ("NO") | **Sí** | Cancela la operación de cambio de estado (`onClick`). | Cierra el diálogo sin alterar la cuenta ni disparar peticiones. | ✅ Entregado |
| `mdlVisorFirma` | Ventana Modal | No | Permite previsualizar el trazo digital de la firma. | Despliega contenedor con la imagen rasterizada almacenada. | ✅ Entregado |
| `btnDescargarFirma` | Botón de Acción | No | Descarga el archivo de imagen de la firma (`onClick`). | Gatilla descarga directa del archivo PNG/JPG. | ✅ Entregado |
| `btnCerrarVisorFirma` | Botón Secundario | No | Cierra el visor de firma digital (`onClick`). | Oculta `#mdlVisorFirma`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | **Unicidad de Identidades y Credenciales** | No pueden coexistir dos cuentas de usuario con el mismo número de documento de identidad (DNI/CE) o con el mismo nombre de usuario (`username`) en el sistema. Si se detecta colisión, se rechaza la transacción. | Bloqueante / Integridad |
| `RN-GLO-002` | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Toda operación de visualización, creación, edición, reseteo de claves y cambio de estado exige la validación previa del token JWT y la posesión activa del rol y scope correspondiente (`fija:usuarios:read`, `fija:usuarios:write`, `fija:usuarios:state`). | Bloqueante / Seguridad |
| `RN-USR-001` | **Validación de Documentos de Identidad Nacional (Perú)** | Para `DNI`: exactamente 8 dígitos numéricos (regex `^[0-9]{8}$`). Para `CARNET DE EXTRANJERÍA`: entre 9 y 12 caracteres alfanuméricos (regex `^[a-zA-Z0-9]{9,12}$`). No se admiten espacios ni caracteres especiales. | Bloqueante / Validación de Formato |
| `RN-USR-002` | **Complejidad de Contraseñas y Notificación Asíncrona** | La contraseña debe tener longitud mínima de 8 caracteres, al menos 1 mayúscula, 1 minúscula, 1 número y 1 carácter especial (`@$!%*?&#._-`). Al actualizarse, se hashea mediante BCrypt (factor $\ge 12$) y se despacha notificación asíncrona por correo al usuario. | Bloqueante / Seguridad CoE |
| `RN-USR-003` | **Credencial Temporal "Establecer como DNI" y Forzado de Cambio** | Al pulsar el botón de acción rápida `btnAutocompletarDni`, se asigna el número de documento como contraseña temporal y se marca automáticamente el flag `mustChangePassword = true`. En su siguiente inicio de sesión, el usuario es interceptado obligatoriamente para cambiar su credencial. | Transicional / Usabilidad y Seguridad |
| `RN-USR-005` | **Especificaciones y Repositorio de Firma Gráfica Digital** | La imagen de firma debe estar en formato PNG o JPG, con resolución nítida y tamaño máximo de **2 MB**. Se almacena de forma segura en bucket cloud privado cifrado para su estampado en Actas de Certificación de obra. | Bloqueante / Calidad de Archivo |
| `RN-USR-006` | **Integridad de Pertenencia Única a Empresa Colaboradora (EECC)** | Todo usuario pertenece a una única Empresa Colaboradora (o TDP interno). Aunque posea múltiples perfiles o subproyectos de Fija o +Despliegue, su adscripción contractual patronal es unitaria e indivisible. | Bloqueante / Integridad Organizacional |
| `RN-USR-007` | **Matriz de Validación Presupuestal Escalonada Fija** | La potestad de validar presupuestos en Red Fija se rige por la tupla $\langle \text{Proyecto}, \text{Jefatura Territorial}, \text{Nivel de Validación} \rangle$, donde el nivel puede ser `Ninguno`, `Nivel 1` (Revisión técnica inicial) o `Nivel 2` (Aprobación financiera vinculante). | Gobernanza / Control Presupuestal |
| `RN-USR-008` | **Parametrización y Roles de Firma Digital (Fija y +Despliegue)** | La potestad de firmar actas técnicas queda condicionada a la asignación de uno de los 4 roles institucionales (`Gerente`, `Jefe TDP`, `Empresa Colaboradora`, `Supervisor`) y a la selección de los subproyectos autorizados. Si el usuario pertenece a una EECC, su firma queda circunscrita a las obras de su empresa. | Bloqueante / Gobernanza de Certificación |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito en Registro/Edición:** `MSG-FIJ-SUC-069`  
  *Texto oficial:* `"El usuario ha sido registrado y configurado exitosamente en el sistema."`
* **Mensaje de Éxito en Cambio de Contraseña:** `MSG-FIJ-SUC-069A`  
  *Texto oficial:* `"La contraseña del usuario ha sido actualizada correctamente."`
* **Mensaje de Éxito en Conmutación de Estado:** `MSG-FIJ-SUC-069B`  
  *Texto oficial:* `"El estado del usuario ha sido actualizado satisfactoriamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-FIJ-ERR-002`: `"El DNI o usuario ya se encuentra registrado en el sistema."`
  * `MSG-FIJ-ERR-003`: `"Debe completar todos los campos obligatorios del usuario antes de guardar."`
  * `MSG-FIJ-ERR-004`: `"Las contraseñas ingresadas no coinciden. Verifique e intente nuevamente."`
  * `MSG-FIJ-ERR-005`: `"El archivo de firma seleccionado debe ser una imagen válida (PNG o JPG) y no exceder los 2 MB."`
* **Mensaje de Confirmación (Diálogo Modal):**  
  * `MSG-FIJ-CNF-069`: `"¿Está seguro de desactivar/activar este usuario?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Queda estrictamente prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar sesgos con el sistema heredado. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción reactiva en el nuevo sistema Angular 18+.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnAgregarUsuario` (Botón Primario `+ Add`):**
  * *Función Operativa:* Inicia el flujo de creación de un nuevo usuario en la plataforma.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Requiere scope `fija:usuarios:write`. Inicializa un nuevo `FormGroup` limpio con validadores reactivos activos, posiciona la vista en la primera pestaña (`tabDatosPersonales`) y abre el diálogo modal `mdlRegistroUsuario`.
  * *Feedback Visual al Usuario:* Apertura animada del modal con foco automático en `cboTipoDocumento`.
* **`tblDirectorioUsuarios` (DataTable Paginado):**
  * *Función Operativa:* Presenta el directorio consolidado de usuarios de Red Fija y dominios integrados.
  * *Evento / Acción Disparadora:* Eventos de cambio de página (`onPageChange`), ordenamiento por encabezado (`onSort`) y filtrado global (`onFilter`).
  * *Validación y Reglas Asociadas:* Recupera registros paginados vía HTTP GET desde el backend; aplica renderizado condicional en badges de estado (`bdgEstadoUsuario`: verde para ACTIVO, gris oscuro para INACTIVO).
  * *Feedback Visual al Usuario:* Skeleton loaders durante la carga y transiciones suaves entre páginas.
* **`txtNumeroDocumento` (Cuadro de Texto Input):**
  * *Función Operativa:* Captura el documento nacional de identidad o carnet de extranjería.
  * *Evento / Acción Disparadora:* Eventos `onInput` y `onBlur`.
  * *Validación y Reglas Asociadas:* Si `cboTipoDocumento == "DNI"`, aplica máscara estricta de 8 dígitos numéricos (`RN-USR-001`). En `onBlur`, ejecuta validación asíncrona contra el backend para comprobar no duplicidad en tiempo real. Si ya existe, emite `MSG-FIJ-ERR-002`.
  * *Feedback Visual al Usuario:* Borde en color de error y microtexto de advertencia si no cumple con la longitud o si está duplicado.
* **`fupFirmaDigital` (File Uploader de Firma):**
  * *Función Operativa:* Permite cargar el trazo digital de la firma manuscrita para su archivo y estampado en actas de obra.
  * *Evento / Acción Disparadora:* Evento `onChange` al seleccionar archivo en el explorador de archivos.
  * *Validación y Reglas Asociadas:* Verifica extensión (`.png`, `.jpg`, `.jpeg`) y peso ($\le 2\text{ MB}$) conforme a `RN-USR-005`. En caso de formato o peso no permitido, resetea el control y muestra toast de bloqueo `MSG-FIJ-ERR-005`.
  * *Feedback Visual al Usuario:* Renderizado inmediato de miniatura en el contenedor `lblPrevisualizacionFirma` con opción de eliminación.
* **`cboPerfilFija` y `cboPerfilMasDespliegue` (Select2 Multiselect):**
  * *Función Operativa:* Permite asignar uno o múltiples perfiles RBAC específicos de Red Fija y/o +Despliegue a la cuenta del usuario.
  * *Evento / Acción Disparadora:* Evento `onSelectionChange`.
  * *Validación y Reglas Asociadas:* Asegura aislamiento cross-domain (`RN-GLO-002`); los perfiles de cada dominio se catalogan en colecciones independientes.
  * *Feedback Visual al Usuario:* Chips interactivos removibles por cada perfil seleccionado.
* **`btnAutocompletarDni` (Botón de Acción Rápida "DNI" en Modal de Clave):**
  * *Función Operativa:* Asigna instantáneamente el número de documento del usuario como contraseña de acceso temporal.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Copia el valor del documento de identidad en los inputs `txtNuevaContrasena` y `txtConfirmarContrasena`, activando automáticamente la bandera interna `mustChangePassword = true` (`RN-USR-003`).
  * *Feedback Visual al Usuario:* Llenado inmediato de ambos campos con notificación tooltip indicando que el usuario deberá renovar su credencial en el próximo acceso.
* **`dlgConfirmarCambioEstado` y `btnConfirmarEstado` (Diálogo Modal de Estado):**
  * *Función Operativa:* Evita desactivaciones o activaciones accidentales de cuentas mediante confirmación binaria explícita.
  * *Evento / Acción Disparadora:* Clic en `btnConfirmarEstado` ("SÍ").
  * *Validación y Reglas Asociadas:* Dispara mutación HTTP PATCH al backend para conmutar el estado del registro. Si se pulsa "NO", se descarta sin peticiones de red.
  * *Feedback Visual al Usuario:* Cierre del diálogo, toast de éxito `MSG-FIJ-SUC-069B` y actualización instantánea del badge de la fila sin recarga completa de página.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:**  
  La vista se organiza bajo un esquema de cabecera fija con toolbar de utilidades (búsqueda rápida, botones de exportación y botón `+ Add`), seguida por el contenedor de la grilla reactiva `tblDirectorioUsuarios` con barra de paginación integrada. Los modales de registro (`mdlRegistroUsuario`) y cambio de clave (`mdlCambioPassword`) se montan como componentes Angular Material Dialog (`MatDialog`) aislados.
* **Manejo de Estado Reactivo:**  
  * La pantalla implementa **Angular Signals** para el manejo reactivo del listado de usuarios, los estados de carga (`isLoading`), los filtros de búsqueda y la paginación.
  * El formulario modal de creación/edición se gestiona mediante un `FormGroup` maestro con tres `FormGroups` hijos correspondientes a cada sub-pestaña (`datosPersonalesForm`, `configFijaForm`, `configMasDespliegueForm`), permitiendo validar la completitud de cada pestaña de manera independiente.
  * El control de acceso a nivel de interfaz se aplica mediante la directiva personalizada `*hasPermission`, evaluando en memoria los claims y scopes del token JWT del operador.
* **Flujo de Interacción:**  
  1. *Carga y Exploración:* El Administrador visualiza el directorio con filtros reactivos por nombre, usuario, DNI o contrata.
  2. *Creación Asistida:* Al pulsar `+ Add`, navega secuencialmente por las sub-pestañas "Usuario", "Config. Fija" y "Config. Más Despliegue". El botón "Guardar" permanece habilitado únicamente si los campos mandatorios de filiación y al menos un perfil de acceso se encuentran validados.
  3. *Gestión de Credenciales:* Desde la grilla, un clic en el ícono de llave despliega el diálogo de clave, donde el operador puede escribir una nueva contraseña o presionar "DNI" para reseteo inmediato en un solo clic.
  4. *Conmutación Segura de Estado:* Al hacer clic en el check/cruz de estado, el diálogo emergente solicita confirmación expresa (SÍ/NO). Al confirmar, la fila refleja el cambio de forma atómica.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-069 @smoke @happy_path
Escenario: Registro exitoso de nueva cuenta de usuario con configuración cross-domain y firma digital
  Dado que el usuario autenticado posee el rol "ROLE_ADMINISTRADOR" y el scope "fija:usuarios:write"
  Y los catálogos maestros de EECC, perfiles, proyectos y jefaturas se encuentran disponibles
  Cuando el usuario hace clic en el botón "+ Add"
  Y completa en la sub-pestaña "Usuario" los campos obligatorios con DNI válido de 8 dígitos, nombres, apellidos, correo corporativo y empresa colaboradora
  Y adjunta un archivo gráfico de firma en formato PNG de 500 KB
  Y selecciona en la sub-pestaña "Config. Fija" al menos un perfil RBAC, proyecto, jefatura territorial y rol de firma
  Y presiona el botón "Guardar"
  Entonces el sistema valida la no existencia previa del DNI y del usuario
  Y persiste exitosamente la cuenta y las parametrizaciones asociadas
  Y almacena la imagen de firma en el repositorio cloud seguro
  Y muestra el mensaje oficial de éxito "MSG-FIJ-SUC-069"
  Y actualiza la grilla de usuarios mostrando el nuevo registro en estado "ACTIVO"

@HU-FIJ-069 @happy_path @password_reset
Escenario: Restablecimiento rápido de contraseña mediante botón DNI y activación de forzado de cambio
  Dado que el usuario con rol "ROLE_ADMINISTRADOR" visualiza la grilla de usuarios
  Cuando hace clic en el ícono de llave ("Restablecer Clave") de un usuario activo
  Y en el modal de cambio de password hace clic en el botón rápido "DNI"
  Entonces el sistema autocompleta los campos "Contraseña" y "Repita Contraseña" con el número de documento de identidad del usuario
  Cuando el usuario presiona el botón "Aceptar"
  Entonces el sistema cifra la contraseña temporal mediante BCrypt
  Y marca la bandera de forzado de cambio de clave "mustChangePassword = true"
  Y despacha una notificación asíncrona por correo electrónico al usuario informando la actualización de clave
  Y muestra el mensaje oficial "MSG-FIJ-SUC-069A"
  Y cierra el modal de cambio de password

@HU-FIJ-069 @happy_path @toggle_status
Escenario: Conmutación afirmativa del estado de un usuario de ACTIVO a INACTIVO
  Dado que el usuario con rol "ROLE_ADMINISTRADOR" visualiza una cuenta en estado "ACTIVO"
  Cuando hace clic en el control de cambio de estado en la fila correspondiente
  Entonces el sistema despliega el diálogo modal de confirmación con el texto "MSG-FIJ-CNF-069"
  Cuando el usuario presiona el botón "SÍ"
  Entonces el sistema actualiza el estado de la cuenta a "INACTIVO" en el backend
  Y registra el evento en el log de auditoría
  Y muestra el mensaje de confirmación "MSG-FIJ-SUC-069B"
  Y actualiza el badge de estado de la fila a color gris con la etiqueta "INACTIVO"

@HU-FIJ-069 @negative @validation
Escenario: Bloqueo de registro por omisión de campos obligatorios o formato de DNI inválido
  Dado que el usuario se encuentra en el modal de registro de usuario
  Cuando ingresa un número de documento con solo 7 dígitos o deja vacíos los nombres y el correo corporativo
  Y hace clic en el botón "Guardar"
  Entonces el sistema bloquea el envío del formulario
  Y resalta los campos no conformes con bordes de error y mensajes contextuales
  Y muestra el mensaje de bloqueo "MSG-FIJ-ERR-003"
  Y mantiene el modal abierto en la pestaña donde se ubican los errores

@HU-FIJ-069 @negative @business_rule
Escenario: Bloqueo de alta por colisión de DNI o login ya registrado en el sistema
  Dado que ya existe un usuario activo registrado con el DNI "45678901"
  Cuando el administrador intenta registrar un nuevo usuario ingresando dicho DNI "45678901"
  Y presiona el botón "Guardar"
  Entonces el backend intercepta la solicitud y valida el incumplimiento de la regla "RN-GLO-001"
  Y rechaza la transacción retornando código HTTP 409 Conflict
  Y el sistema despliega la alerta de bloqueo con el mensaje oficial "MSG-FIJ-ERR-002"
  Y preserva los datos ingresados en el formulario sin cerrar el modal

@HU-FIJ-069 @negative @password_mismatch
Escenario: Bloqueo por discrepancia entre contraseña y confirmación en modal de reseteo
  Dado que el usuario abrió el modal de cambio de password
  Cuando escribe manualmente dos valores no idénticos en "Contraseña" y "Repita Contraseña"
  Y presiona el botón "Aceptar"
  Entonces el sistema bloquea el envío de la petición
  Y resalta en color de error los campos de contraseña
  Y muestra el mensaje oficial de error "MSG-FIJ-ERR-004"

@HU-FIJ-069 @alternative @cancel
Escenario: Cancelación de la conmutación de estado mediante botón NO
  Dado que el usuario abrió el diálogo modal de confirmación de estado con el mensaje "MSG-FIJ-CNF-069"
  Cuando hace clic en el botón secundario "NO"
  Entonces el sistema cierra inmediatamente el cuadro de diálogo
  Y mantiene la cuenta del usuario en su estado original sin emitir peticiones de modificación al backend
  Y la grilla permanece inalterada
```
