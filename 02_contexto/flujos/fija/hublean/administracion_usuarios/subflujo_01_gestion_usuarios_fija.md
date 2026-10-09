---
flow_id: "SUBFLUJO-HUB-010-01"
domain: "fija"
subdomain: "hublean"
status: "APROBADO"
module: "Mantenimiento"
title: "Sub-Flujo 01: Pestaña Adm. Usuario (Gestión Principal de Cuentas)"
route: "getAdmUsuario#v-pills-home"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-USR-001
  - RN-USR-002
  - RN-USR-003
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Empresa Colaboradora (EECC / TDP)"
  - "Sistema PlanObra HubLean"
parent_flow: "administracion_usuarios.md"
child_flows: []
child_stories:
  - "HU-FIJ-069"
permission_db_id: 431
fg_modulo: 3
---

# Flujo Oficial de Negocio: Sub-Flujo 01: Pestaña Adm. Usuario (Gestión Principal de Cuentas)

> **Identificador Único:** `SUBFLUJO-HUB-010-01`  
> **Dominio / Subdominio:** Fija / HubLean (Co-administración transversal con Dominio +Despliegue)  
> **Ruta Principal (HTTP/REST):** `getAdmUsuario#v-pills-home`  
> **Controlador Backend:** `controllers/cf_hublean_mantenimiento/C_adm_usuario.php`  
> **Modelo de Datos:** `models/mf_hublean_mantenimiento/m_adm_usuario.php`  
> **Vista de Interfaz:** `views/vf_hublean_mantenimiento/v_adm_usuario.php`  
> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC (Permiso DB: `431` - Administración de Usuarios; Roles: ADMINISTRADOR, AUDITORIA, SEGURIDAD)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo del Proceso
Centralizar la gobernanza integral de las cuentas de usuario de la plataforma HubLean, permitiendo la creación, edición, asignación de perfiles cross-domain (Red Fija y +Despliegue), subida de firmas manuscritas digitalizadas, restablecimiento rápido de credenciales y activación/inactivación controlada mediante la pestaña **Adm. Usuario**.

### 1.2 Tabla Principal de Registros y Controles Globales
La vista principal `#v-pills-home` despliega el catálogo maestro de usuarios del sistema con las siguientes especificaciones:

#### A. Botones Globales de Cabecera
Ubicados en la parte superior de la grilla para exportación masiva y creación de cuentas:
* **Exportar PDF:** Descarga el listado consolidado en formato de documento portátil.
* **Exportar Excel:** Genera la hoja de cálculo con el directorio activo de usuarios.
* **Exportar CSV:** Descarga los datos en formato delimitado por comas para ingesta externa.
* **Imprimir:** Abre el diálogo nativo de impresión con estilos optimizados de reporte.
* **Botón `+ Add`:** Despliega el modal `#modalRegistroUsuario` para el alta de un nuevo usuario.

#### B. Columnas de la Tabla Principal de Registros (`#tbUsuario`)

| Columna | Etiqueta en Pantalla | Tipo de Dato | Descripción y Comportamiento |
| :--- | :--- | :--- | :--- |
| **NRO** | `NRO` | Numérico | Correlativo secuencial de la fila renderizada. |
| **USUARIO** | `USUARIO` | Alfanumérico | Login / identificador único de cuenta para autenticación en la plataforma. |
| **NOMBRE** | `NOMBRE` | Texto | Nombres del colaborador. |
| **APE. PATERNO** | `APE. PATERNO` | Texto | Primer apellido del usuario. |
| **APE. MATERNO** | `APE. MATERNO` | Texto | Segundo apellido del usuario. |
| **DNI** | `DNI` | Numérico / Alfanumérico | Documento de identidad (DNI o Carnet de Extranjería). |
| **ESTADO** | `ESTADO` | Badge (`ACTIVO` / `INACTIVO`) | Condición operativa de la cuenta (1: Activo, 0: Inactivo). |
| **EMP. COLAB** | `EMP. COLAB` | Texto | Razón social de la empresa colaboradora o entidad interna (ej. `TDP`, `COBRA`, `LARI`, etc.). |
| **FIRMA** | `FIRMA` | Botón Ícono | Control para descargar o visualizar la imagen de la firma digitalizada registrada. |
| **ACCIÓN** | `ACCIÓN` | Barra de Botones | Controles operacionales por fila: Editar (Lápiz), Restablecer Clave (Llave) y Cambiar Estado (Check/Cruz). |

---

### 1.3 Modal de Creación y Edición (`#modalRegistroUsuario`)
El formulario modal de registro y actualización se organiza en **tres sub-pestañas obligatorias**:

#### 1. Sub-pestaña "Usuario" (Datos Personales)
* **Documento de Identidad:** Selector desplegable para definir el tipo de documento (`DNI` [8 dígitos numéricos] o `Carnet de Extranjería`) acompañado del campo de texto obligatorio para el número de documento.
* **Nombres:** Campo de texto obligatorio para los nombres completos.
* **Apellidos:** Dos campos de texto obligatorios: `Apellido Paterno` y `Apellido Materno`.
* **Empresa Colaboradora:** Lista desplegable (`#cmbEmpresaColab`) poblada con las empresas contratas homologadas y Telefónica del Perú (`TDP`).
* **Celular:** Campo de texto numérico opcional.
* **Correo:** Campo de texto obligatorio con validación de formato de correo electrónico corporativo.
* **Cargador de Archivos (Browse):** Selector de archivo gráfico (`fileFirma`) para adjuntar la imagen digitalizada del trazo de firma manuscrita (formatos `.png`, `.jpg`).

#### 2. Sub-pestaña "Config. Fija" (Accesos Red Fija)
* **Parámetros Permiso:** Selector múltiple (`#cmbPerfil`) para asignar uno o más perfiles de acceso RBAC específicos de Red Fija.
* **Parámetros Validación:** Configuración para el flujo de validación y certificación de obras de Red Fija:
  - **Proyecto:** Selector múltiple (`#cmbProyecto`) con los proyectos asignados.
  - **Jefatura:** Selector múltiple (`#cmbJefatura`) con las jefaturas territoriales autorizadas.
  - **Nivel:** Selector de nivel jerárquico de aprobación (`Nivel 1` o `Nivel 2`).
* **Parámetros Firma Digital:** Configuración de facultades de firma en actas y documentos técnicos de Planta Externa / Interna:
  - **Roles:** Selector de rol funcional de firma (`Gerente`, `Jefe TDP`, `Empresa Colaboradora`, `Supervisor`).
  - **Subproyecto:** Selector múltiple (`#cmbSubProyecto`) de los subproyectos en los que el usuario tiene potestad de firmar.

#### 3. Sub-pestaña "Config. Más Despliegue" (Accesos Dominio +Despliegue)
Gobierna la habilitación de roles y subproyectos en el módulo de Despliegue Móvil y Plan Obra 2.1:
* **Perfil:** Selector múltiple (`#cmbPerfilMasDesp`) para los perfiles específicos de +Despliegue.
* **Roles:** Selector de roles operativos de despliegue (`#cmbRolMasDesp`).
* **Subproyecto:** Selector múltiple (`#cmbSubProyectoMasDes`) con los subproyectos asignados.
* **Empresa Colaboradora:** Selector específico de la contrata asignada para operaciones de +Despliegue.

---

### 1.4 Acciones a Nivel de Fila (Columna `ACCIÓN`)

1. **Editar (Ícono Lápiz):**  
   Invoca el servicio backend `openModalEditarUsuario`, recupera la configuración de la cuenta y abre el modal con todos los datos precargados en las tres sub-pestañas para su modificación.
2. **Restablecer Contraseña (Ícono Llave):**  
   Despliega el modal `#modalChangePassword` ("Cambio de password"):
   - Solicita los campos: `Contraseña` y `Repita Contraseña`.
   - **Botón Rápido `DNI`:** Al hacer clic, autocompleta automáticamente ambos campos de clave utilizando el número de documento de identidad del usuario como contraseña por defecto.
   - Botón `Aceptar` para persistir el hash de la nueva clave en la base de datos.
3. **Cambiar Estado (Íconos Check / Cruz):**  
   Permite conmutar el estado del usuario entre `ACTIVO` (1) e `INACTIVO` (0):
   - Muestra un pop-up modal de confirmación obligatorio:  
     `"¿Está seguro de desactivar/activar este usuario?"`
   - Ofrece dos botones interactivos: **SÍ** (confirma la transacción en backend) y **NO** (cancela la operación sin alterar el registro).

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operacional de Gestión de Cuentas (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_pantalla ["1. Vista Principal: Adm. Usuario"]
        start_node(["🟢 Inicio: Acceso a getAdmUsuario"])
        act_render_grid["📊 Renderizar Tabla tbUsuario con Columnas:<br>NRO, USUARIO, NOMBRE, APE. PATERNO, APE. MATERNO,<br>DNI, ESTADO, EMP. COLAB, FIRMA, ACCIÓN"]
        act_global_btns{"❓ ¿Acción Global en Cabecera?"}
        act_row_action{"❓ ¿Acción por Fila (Columna ACCIÓN)?"}
    end

    subgraph sub_globales ["2. Operaciones Globales"]
        act_export["📥 Clic en Exportar (PDF, Excel, CSV o Imprimir)"]
        act_click_add["➕ Clic en Botón + Add (Agregar Usuario)"]
        act_open_modal["📝 Abrir Modal #modalRegistroUsuario (3 Sub-pestañas)"]
    end

    subgraph sub_modal ["3. Modal de Usuario (3 Sub-Pestañas)"]
        tab_usr["👤 Sub-pestaña 'Usuario':<br>• Tipo Doc (DNI/CE) + Número<br>• Nombres y Apellidos (Paterno/Materno)<br>• EECC (TDP/Contrata), Celular, Correo<br>• Selector Archivo Firma (Browse)"]
        tab_fija["🏢 Sub-pestaña 'Config. Fija':<br>• Parámetros Permiso: Perfil múltiple<br>• Parámetros Validación: Proyecto, Jefatura, Nivel (1 o 2)<br>• Parámetros Firma Digital: Rol y Subproyecto"]
        tab_desp["🚀 Sub-pestaña 'Config. Más Despliegue':<br>• Perfil múltiple, Roles, Subproyecto y EECC"]
        act_save_usr["💾 Clic en Botón Aceptar"]
        gw_check_dupl{"❓ ¿DNI o Login Duplicado en BD?"}
        act_reject_dupl["🚫 Bloqueo: 'El DNI o Usuario ya se encuentra registrado'"]
        act_persist_usr["💾 Persistir Cuenta, Firma y Relaciones Cross-Domain"]
    end

    subgraph sub_fila_acciones ["4. Acciones Específicas por Fila"]
        %% Editar
        act_click_edit["✏️ Clic en Ícono Lápiz (Editar)"]
        act_preload_modal["📝 Precargar Modal con Datos Existentes"]
        
        %% Password
        act_click_key["🔑 Clic en Ícono Llave (Restablecer Clave)"]
        modal_pwd["🔒 Modal 'Cambio de password':<br>Campos Contraseña y Repita Contraseña"]
        act_btn_dni["⚡ Clic en Botón 'DNI':<br>Autocompletar claves con Documento de Identidad"]
        act_save_pwd["💾 Clic en Aceptar: Actualizar Hash de Contraseña"]

        %% Estado
        act_click_toggle["🔄 Clic en Check/Cruz (Cambiar Estado)"]
        popup_confirm{"⚠️ Pop-up Confirmación:<br>¿Está seguro de desactivar/activar este usuario?"}
        act_cancel_toggle["❌ Clic en NO: Operación Cancelada"]
        act_confirm_toggle["✅ Clic en SÍ: Conmutar Estado (1 / 0)"]
    end

    subgraph sub_fin ["5. Cierre y Trazabilidad"]
        act_log_audit["📝 Registrar Evento en Log de Auditoría"]
        act_refresh_view["🔄 Actualizar Grilla tbUsuario"]
        end_node(["🔴 Fin: Operación de Usuario Completada"])
    end

    start_node --> act_render_grid
    act_render_grid --> act_global_btns
    act_render_grid --> act_row_action

    act_global_btns -->|"Exportar / Imprimir"| act_export
    act_global_btns -->|"+ Add"| act_click_add
    act_click_add --> act_open_modal

    act_open_modal --> tab_usr
    tab_usr --> tab_fija
    tab_fija --> tab_desp
    tab_desp --> act_save_usr
    act_save_usr --> gw_check_dupl

    gw_check_dupl -->|"Sí"| act_reject_dupl
    gw_check_dupl -->|"No"| act_persist_usr
    act_persist_usr --> act_log_audit

    %% Acciones Fila
    act_row_action -->|"Lápiz (Editar)"| act_click_edit
    act_click_edit --> act_preload_modal
    act_preload_modal --> tab_usr

    act_row_action -->|"Llave (Clave)"| act_click_key
    act_click_key --> modal_pwd
    modal_pwd --> act_btn_dni
    act_btn_dni --> act_save_pwd
    modal_pwd --> act_save_pwd
    act_save_pwd --> act_log_audit

    act_row_action -->|"Check/Cruz (Estado)"| act_click_toggle
    act_click_toggle --> popup_confirm
    popup_confirm -->|"NO"| act_cancel_toggle
    popup_confirm -->|"SÍ"| act_confirm_toggle
    act_confirm_toggle --> act_log_audit

    act_log_audit --> act_refresh_view
    act_refresh_view --> end_node
```

---

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Controles de la Tabla Principal y Cabecera

| Control / Botón | Tipo de Elemento | Acción y Comportamiento |
| :--- | :--- | :--- |
| **PDF** | Botón de exportación | Genera y descarga el archivo PDF con el directorio de usuarios. |
| **Excel** | Botón de exportación | Exporta el listado consolidado en hoja `.xlsx`. |
| **CSV** | Botón de exportación | Exporta los registros en formato texto plano `.csv`. |
| **Imprimir** | Botón de reporte | Lanza la ventana de impresión del navegador. |
| **`+ Add`** | Botón de acción (`#btnAddUsuario`) | Abre el modal `#modalRegistroUsuario` en modo inserción limpia. |
| **Firma (Ícono)** | Botón de fila (`#btnVerFirma`) | Abre ventana flotante para visualizar o descargar el archivo de firma manuscrita. |
| **Editar (Lápiz)** | Botón de fila (`#btnEditarUsuario`) | Precarga el modal `#modalRegistroUsuario` para edición. |
| **Restablecer (Llave)** | Botón de fila (`#btnResetPassword`) | Abre modal `#modalChangePassword`. |
| **Cambiar Estado (Check/Cruz)** | Botón de fila (`#btnToggleEstado`) | Abre pop-up de confirmación interactivo SÍ/NO. |

---

### 3.2 Campos del Modal de Usuario (`#modalRegistroUsuario`)

| Sub-Pestaña | Campo / Selector | Control HTML | Obligatorio | Regla de Validación y Formato |
| :--- | :--- | :--- | :---: | :--- |
| **Usuario** | Tipo Documento | Desplegable | Sí | Opciones: `DNI` o `Carnet de Extranjería`. |
| **Usuario** | Número Documento | Input Text (`#dni`) | Sí | Exactamente 8 dígitos numéricos para DNI; validación de unicidad en BD. |
| **Usuario** | Nombres | Input Text (`#nombre`) | Sí | Texto alfabético. |
| **Usuario** | Apellido Paterno | Input Text (`#apellidoP`) | Sí | Texto alfabético. |
| **Usuario** | Apellido Materno | Input Text (`#apellidoM`) | Sí | Texto alfabético. |
| **Usuario** | Empresa Colaboradora | Desplegable (`#cmbEmpresaColab`) | Sí | Lista oficial de contratas y `TDP`. |
| **Usuario** | Celular | Input Text (`#celular`) | No | Numérico opcional (9 dígitos). |
| **Usuario** | Correo | Input Email (`#correo`) | Sí | Formato estándar de correo corporativo. |
| **Usuario** | Firma Manuscrita | File Input (`#fileFirma`) | Sí (en alta) | Formatos válidos `.jpg`, `.png`. Réplica automática a servidores Fija y +Despliegue. |
| **Config. Fija** | Perfiles Fija | Select2 Múltiple (`#cmbPerfil`) | Sí | Lista de perfiles RBAC activos para Red Fija. |
| **Config. Fija** | Proyectos (Validación) | Select2 Múltiple (`#cmbProyecto`) | No | Proyectos asignados para validación de obra. |
| **Config. Fija** | Jefaturas (Validación) | Select2 Múltiple (`#cmbJefatura`) | No | Jefaturas territoriales autorizadas. |
| **Config. Fija** | Nivel (Validación) | Desplegable (`#cmbNivel`) | No | Opciones: `Nivel 1` o `Nivel 2`. |
| **Config. Fija** | Rol Firma Digital | Desplegable (`#cmbRolFirma`) | No | Opciones: `Gerente`, `Jefe TDP`, `Empresa Colaboradora`, `Supervisor`. |
| **Config. Fija** | Subproyectos Firma | Select2 Múltiple (`#cmbSubProyecto`) | No | Subproyectos habilitados para firma digital. |
| **Config. +Despliegue** | Perfil +Despliegue | Select2 Múltiple (`#cmbPerfilMasDesp`) | No | Perfiles de acceso en +Despliegue. |
| **Config. +Despliegue** | Rol +Despliegue | Select2 Múltiple (`#cmbRolMasDesp`) | No | Roles funcionales de +Despliegue. |
| **Config. +Despliegue** | Subproyecto +Despliegue | Select2 Múltiple (`#cmbSubProyectoMasDes`) | No | Subproyectos asignados en +Despliegue. |
| **Config. +Despliegue** | EECC +Despliegue | Desplegable (`#cmbEmpresaColabMasDesp`) | No | Contrata asignada para obras de +Despliegue. |

---

### 3.3 Modales de Fila: Cambio de Password y Confirmación de Estado

#### A. Modal de Cambio de Password (`#modalChangePassword`)
* **Contraseña:** Campo tipo password (`#txtPassword`).
* **Repita Contraseña:** Campo tipo password (`#txtRepeatPassword`).
* **Botón `DNI`:** Al hacer clic, toma el valor del documento de identidad del usuario y lo asigna inmediatamente en ambos inputs.
* **Aceptar / Cancelar:** Valida coincidencia exacta de ambos campos y persiste el nuevo hash en `usuario`.

#### B. Pop-up de Confirmación de Activación / Inactivación
* **Mensaje:** `"¿Está seguro de desactivar/activar este usuario?"`
* **Botón SÍ:** Ejecuta `POST /activarDesacUsuarioAdm` actualizando el campo `flg_estado` (1 / 0) y disparando el log.
* **Botón NO:** Cierra el cuadro sin alterar la base de datos.

---

## 4. Catálogo de Reglas de Negocio Vinculadas

| Código | Regla de Negocio | Tipo | Criterio de Aceptación |
| :--- | :--- | :---: | :--- |
| **`RN-GLO-001`** | **Unicidad de Usuario y DNI** | Integridad | No pueden coexistir dos usuarios con el mismo DNI o login. Si se detecta duplicado, bloquea el alta y emite alerta. |
| **`RN-GLO-002`** | **Aislamiento RBAC Multi-Dominio** | Autorización | Los permisos y configuraciones de Red Fija y +Despliegue son independientes y coexisten en la misma cuenta. |
| **`RN-USR-001`** | **Atributos Obligatorios de Filiación** | Validación | Nombres, Apellidos, Tipo/Nro Documento, Correo y Empresa Colaboradora son estrictamente obligatorios. |
| **`RN-USR-002`** | **Reset Rápido con Botón DNI** | Usabilidad / Seguridad | El botón rápido asigna el DNI como clave por defecto, exigiendo cambio de credencial en el primer login. |
| **`RN-USR-003`** | **Confirmación Obligatoria de Cambio de Estado** | Poka-Yoke Operativo | Toda desactivación o reactivación requiere confirmación afirmativa en el pop-up SÍ/NO para evitar cortes no deseados de acceso. |

---

## 5. Escenarios de Excepción y Notificaciones

| Código | Condición de Disparo | Comportamiento del Sistema | Mensaje Desplegado en Pantalla |
| :--- | :--- | :--- | :--- |
| `EX-USR-001` | Intento de guardar con DNI o Login preexistente en la base de datos. | Bloquea la transacción y mantiene el modal abierto. | *"El DNI o Usuario ya se encuentra registrado en el sistema"* |
| `EX-USR-002` | Discrepancia entre "Contraseña" y "Repita Contraseña" en modal de password. | Impide el guardado y resalta los campos en rojo. | *"Las contraseñas ingresadas no coinciden. Verifique e intente nuevamente."* |
| `EX-USR-003` | Omisión de campos obligatorios en pestaña "Usuario" (Nombres, Correo, EECC). | Bloquea el envío y enfoca los campos faltantes. | *"Debe completar todos los campos obligatorios del usuario antes de guardar."* |
| `EX-USR-004` | Clic en botón "NO" del pop-up de confirmación de estado. | Aborta la solicitud sin modificar el valor en base de datos. | *(Cierre silencioso del modal, grilla inalterada)* |
