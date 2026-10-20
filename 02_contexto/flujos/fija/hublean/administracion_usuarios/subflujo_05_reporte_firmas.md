---
flow_id: "SUBFLUJO-HUB-010-05"
domain: "fija"
subdomain: "hublean"
status: "APROBADO"
module: "Mantenimiento"
title: "Sub-Flujo 05: Reporte de Firmas Digitalizadas (Fija / Despliegue)"
route: "getAdmUsuario#tabReporteFirma"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-SIG-001
  - RN-SIG-002
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Auditor de Calidad y Certificación"
  - "Sistema PlanObra HubLean"
parent_flow: "administracion_usuarios.md"
child_flows: []
child_stories:
  - "HU-FIJ-073"
permission_db_id: 431
fg_modulo: 3
---

# Flujo Oficial de Negocio: Sub-Flujo 05: Reporte de Firmas Digitalizadas (Fija / Despliegue)

> **Identificador Único:** `SUBFLUJO-HUB-010-05`  
> **Dominio / Subdominio:** Fija / HubLean (Co-administración transversal con Dominio +Despliegue)  
> **Ruta Principal (HTTP/REST):** `getAdmUsuario#tabReporteFirma`  
> **Controlador Backend:** `controllers/cf_hublean_mantenimiento/C_adm_usuario.php`  
> **Modelo de Datos:** `models/mf_hublean_mantenimiento/m_adm_usuario.php`  
> **Vista de Interfaz:** `views/vf_hublean_mantenimiento/v_adm_usuario.php`  
> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC / Auditor de Calidad (Permiso DB: `431`)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo del Proceso
Actuar como el **directorio visual oficial de usuarios autorizados** con firma digitalizada para la suscripción de actas de obra, certificaciones de campo y documentos contractuales tanto en **Red Fija** (`#tabReporteFirma`) como en **+Despliegue** (`#tabReporteFirmaDespliegue`).

Permite fiscalizar la existencia, legibilidad y correspondencia jurídica de los trazos gráficos subidos al sistema, ofreciendo edición inmediata de la ficha del colaborador.

---

## 2. Directorio Visual de Firmas y Estructura de Tabla

La grilla operativa desplegada en ambas pestañas presenta la siguiente estructura de columnas oficial:

| Columna | Etiqueta en Pantalla | Tipo de Dato | Significado y Comportamiento Operativo |
| :--- | :--- | :--- | :--- |
| **NRO** | `NRO` | Numérico | Correlativo de la fila. |
| **NOMBRE** | `NOMBRE` | Texto | Nombres y apellidos completos del usuario. |
| **USUARIO** | `USUARIO` | Alfanumérico | Login / identificador de cuenta en la plataforma. |
| **ESTADO** | `ESTADO` | Badge (`ACTIVO` / `INACTIVO`) | Estado operacional de la cuenta del colaborador. |
| **DNI** | `DNI` | Numérico / Alfanumérico | Documento de identidad registrado. |
| **FIRMA** | `FIRMA` | Imagen Gráfica / Thumbnail | **Renderiza visualmente el trazo de la firma subida** en miniatura, permitiendo clic para ampliar o descargar el archivo original. |
| **CARGO** | `CARGO` | Texto | Cargo técnico o jerárquico asignado (ej. *Supervisor de Obra*, *Jefe TDP*, *Gerente*). |
| **EMPRESA** | `EMPRESA` | Texto | Empresa colaboradora (contrata) o `Telefónica del Perú (TDP)`. |
| **ACCIÓN** | `ACCIÓN` | Botón Ícono (Lápiz) | **Permite la edición directa:** Al pulsar el ícono de lápiz, abre de forma inmediata el modal `#modalRegistroUsuario` precargado para sustituir la imagen de firma o corregir datos filiatorios. |

---

## 3. Diagrama de Flujo del Proceso

### 3.1 Flujo Operacional del Reporte de Firmas (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_acceso ["1. Acceso a Directorio de Firmas"]
        start_node(["🟢 Inicio: Clic en Pestaña Reporte de Firmas (Fija o Despliegue)"])
        act_fetch_data["📥 Consultar Catálogo de Firmas vía getDigitalSingFija() / getDigitalSingDespliegue()"]
        act_render_table["📊 Renderizar Tabla con Columnas:<br>NRO, NOMBRE, USUARIO, ESTADO, DNI, FIRMA, CARGO, EMPRESA, ACCIÓN"]
    end

    subgraph sub_operaciones ["2. Inspección y Acciones"]
        act_choice{"❓ ¿Acción Operativa Seleccionada?"}
        
        %% Inspección Visual
        act_view_sign["🔍 Clic sobre Miniatura de Firma: Ampliar / Descargar Trazo"]
        act_validate_quality["👁️ Verificar Nitidez y Correspondencia Jurídica"]

        %% Edición Directa
        act_click_pencil["✏️ Clic en Ícono Lápiz (Columna ACCIÓN)"]
        act_open_user_modal["📝 Abrir Modal #modalRegistroUsuario con Datos Precargados"]
        act_replace_sign["📤 Cargar Nuevo Archivo de Firma (Browse) y Guardar"]
        act_replicate_sign["💾 Replicar Imagen a Servidores de Firma Fija y +Despliegue"]
    end

    subgraph sub_fin ["3. Cierre y Actualización"]
        act_refresh_grid["🔄 Actualizar Grilla con Nuevo Trazo de Firma"]
        end_node(["🔴 Fin: Directorio de Firmas Verificado / Actualizado"])
    end

    start_node --> act_fetch_data
    act_fetch_data --> act_render_table
    act_render_table --> act_choice

    act_choice -->|"Inspección / Descarga"| act_view_sign
    act_view_sign --> act_validate_quality
    act_validate_quality --> end_node

    act_choice -->|"Edición Directa (Lápiz)"| act_click_pencil
    act_click_pencil --> act_open_user_modal
    act_open_user_modal --> act_replace_sign
    act_replace_sign --> act_replicate_sign
    act_replicate_sign --> act_refresh_grid
    act_refresh_grid --> end_node
```

---

## 4. Matriz de Componentes UI y Especificación Técnica

| ID Elemento HTML | Componente | Tipo de Control | Comportamiento |
| :--- | :--- | :--- | :--- |
| `#tabReporteFirma` | Pestaña Firmas Fija | Tab Navigation | Invoca carga de firmas de Red Fija. |
| `#tabReporteFirmaDespliegue` | Pestaña Firmas Despliegue | Tab Navigation | Invoca carga de firmas de +Despliegue. |
| `#imgFirmaPreview` | Vista Previa de Firma | Miniatura `<img>` | Renderiza el trazo gráfico con fondo transparente / blanco. |
| `#btnEditarFirmaUsuario` | Ícono Lápiz en Acción | Botón de Acción | Dispara `openModalEditarUsuario(idUsuario)`. |

---

## 5. Reglas de Negocio Vinculadas

| Código | Regla de Negocio | Tipo | Criterio de Aceptación |
| :--- | :--- | :---: | :--- |
| **`RN-SIG-001`** | **Renderizado Visual Obligatorio del Trazo** | Usabilidad / Auditoría | La columna `FIRMA` no debe mostrar una ruta o texto, sino renderizar visualmente la imagen del trazo manuscrito subido. Si el usuario no tiene firma, muestra badge *"PENDIENTE"*. |
| **`RN-SIG-002`** | **Edición Directa de Credenciales y Firma** | Operatividad | El ícono de lápiz en la columna `ACCIÓN` debe permitir la modificación inmediata de la ficha sin obligar a cambiar a la pestaña 1. |
| **`RN-SIG-003`** | **Réplica Bidireccional de Imagen de Firma** | Arquitectura / Cloud | Toda firma actualizada mediante edición directa se sincroniza de inmediato tanto en el repositorio de Red Fija (`obra2.0`) como en el de +Despliegue (`obra2.1`). |

---

## 6. Escenarios de Excepción

| Código | Disparador | Comportamiento del Sistema | Mensaje en Pantalla |
| :--- | :--- | :--- | :--- |
| `EX-SIG-001` | Archivo de firma no localizado en el repositorio de almacenamiento. | Muestra un ícono de imagen no disponible y notifica al usuario. | *"No se encontró el archivo de firma en el servidor. Actualice la firma del usuario."* |
| `EX-SIG-002` | Subida de archivo no gráfico (ej. `.pdf`, `.docx`) al intentar reemplazar la firma. | Rechaza el archivo en el modal y exige extensiones `.png` o `.jpg`. | *"El formato de archivo no es válido. Solo se admiten imágenes JPG o PNG."* |
