---
id: HU-USR-001
title: Bandeja DataTable de Usuarios, Búsqueda Multicriterio, Soft Delete y Descarga de Firma Digital
epic: Mantenimiento de Maestros
domain: usuarios
bounded_context: administracion_usuarios
shared_dependencies:
  - seguridad
  - firmas_digitales
prerequisites: []
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-006
  - RN-USR-005
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `usuarios` (Administración Central de Identidades y Seguridad)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su requerimiento base.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información técnica o dependencias de infraestructura a precisar durante la fase de arquitectura.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-USR-001`
- **Título de la Historia:** Bandeja DataTable de Usuarios, Búsqueda Multicriterio, Soft Delete y Descarga de Firma Digital
- **Sistema Origen (Legacy):** HubLean / Plan de Obras (Módulo de Mantenimiento de Maestros - `HL-134`)
- **Módulo Funcional:** Registro y Gestión de Usuarios / Seguridad
- **Rol de Usuario (Como):** Administrador de Seguridad / Gestor Integratel
- **Acción / Necesidad (Quiero):** Visualizar, filtrar, paginar, activar/desactivar y exportar la lista de usuarios del sistema, así como inspeccionar y descargar sus firmas digitales asociadas.
- **Valor / Beneficio (Para):** Garantizar la administración centralizada y el control de accesos de todo el personal interno de Telefónica y de las Empresas Colaboradoras (EECC).

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El ecosistema opera con múltiples contratas externas (Cobra, Comfica, Dominion, etc.) y gestores internos. Se requiere una bandeja unificada de alto rendimiento con capacidades de búsqueda reactiva, conmutación rápida de estado (soft delete) y gestión visual del repositorio de rúbricas digitales.
- **Paso previo en la operación (✅ Entregado):**  
  El Administrador accede al menú principal de *Mantenimiento* $\rightarrow$ *Gestión de Usuarios* tras autenticarse con credenciales válidas y rol `ROLE_GESTOR_INTEGRATEL` o `ROLE_ADMIN_SEGURIDAD`.
- **Paso posterior en la operación (✅ Entregado):**  
  Desde la grilla el usuario puede iniciar la edición de datos generales (`HU-USR-003`), resetear credenciales (`HU-USR-002`), o parametrizar permisos para Fija (`HU-USR-004`) y Más Despliegue (`HU-USR-005`).
- **Premisa de Estado Operativo:**  
  Los registros de usuario nunca se eliminan físicamente de la base de datos (invariante de Soft Delete / Inactivación Lógica).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles de Cabecera, Paginación y Exportación

| Control en Pantalla | Tipo de Control | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Selector de Paginación** | Select dropdown | Opciones cerradas: `10`, `15`, `25`, `50`, `Todos`. Por defecto: `15`. | ✅ Dato entregado. |
| **Buscador General** | Input reactivo | Búsqueda reactiva tipo LIKE en tiempo real sobre `NOMBRES`, `APELLIDOS`, `DNI`, `USUARIO` y `EECC`. | ✅ Dato entregado. |
| **Botón Copiar** | Botón de acción | Copia al portapapeles del navegador los registros visibles en formato tabular. | ✅ Dato entregado. |
| **Botón Imprimir** | Botón de acción | Invoca vista de impresión optimizada sin elementos de navegación. | ✅ Dato entregado. |
| **Botón Exportar CSV** | Botón de acción | Genera descarga de archivo `.csv` codificado en UTF-8 con BOM. | ✅ Dato entregado. |
| **Botón Exportar Excel** | Botón de acción | Genera descarga de archivo `.xlsx` estructurado con cabeceras estilizadas. | ✅ Dato entregado. |
| **Botón Exportar PDF** | Botón de acción | Genera archivo `.pdf` con reporte formal en formato horizontal (Landscape). | ✅ Dato entregado. |
| **Botón Nuevo Usuario** | Botón Primario | Abre modal para registro de nuevo usuario (`HU-USR-003`). | ✅ Dato entregado. |

### 3.2 Columnas de la Grilla (DataTable) y Acciones por Registro

| Columna en Grilla | Tipo de Dato / Control | ¿Obligatorio? | Comportamiento y Renderizado | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **ID** | Numérico | **Sí** | Identificador autoincremental único del usuario en el sistema. | ✅ Dato entregado. |
| **USUARIO** | Texto (Username) | **Sí** | Identificador alfanumérico en minúsculas para login (ej: `calvarado`, `jlopez_cobra`). | ✅ Dato entregado. |
| **NOMBRE** | Texto | **Sí** | Nombres de pila del usuario. Soporta nombres simples o compuestos. | ✅ Dato entregado. |
| **APELLIDO PATERNO** | Texto | **Sí** | Primer apellido del usuario. | ✅ Dato entregado. |
| **APELLIDO MATERNO** | Texto | **Sí** | Segundo apellido del usuario. | ✅ Dato entregado. |
| **DNI / DOCUMENTO** | Texto numérico | **Sí** | Número de documento nacional o carnet de extranjería. | ✅ Dato entregado. |
| **EECC** | Texto | **Sí** | Razón social de la Empresa Colaboradora asociada (ej: `TELEFÓNICA`, `COBRA PERÚ S.A.`). | ✅ Dato entregado. |
| **ESTADO** | Badge visual / Switch | **Sí** | Renderiza badge `ACTIVO` (verde) o `INACTIVO` (rojo). Switch interactivo para cambio de estado inmediato. | ✅ Dato entregado. |
| **FIRMA** | Botón / Indicador | No | Si cuenta con archivo de firma, muestra botón de descarga directa de la imagen; si no, etiqueta "Sin Firma". | ✅ Dato entregado. |
| **Acción: Editar** | Botón Icono Lápiz | **Sí** | Abre modal de edición integral con los datos del usuario. | ✅ Dato entregado. |
| **Acción: Cambiar Contraseña**| Botón Icono Llave | **Sí** | Abre modal de reseteo y actualización segura de credenciales (`HU-USR-002`). | ✅ Dato entregado. |
| **Acción: Desactivar** | Botón Icono Bloqueo | **Sí** | Solicita confirmación para suspender los accesos del usuario de forma inmediata. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:** La creación o edición de campos individuales del usuario se gestiona en `HU-USR-002` a `HU-USR-005`.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Autenticación y Rol Activo** | Solo usuarios autenticados con rol de administración acceden a la bandeja. | ✅ Validado. |
| **`RN-GLO-006`** | **Estándar de Archivos** | Las exportaciones deben respetar los formatos y codificación corporativa. | ✅ Validado. |
| **`RN-USR-005`** | **Firma Gráfica Digital** | La descarga de firma debe proveer el archivo almacenado en el repositorio cloud privado. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-001`  
  *Texto oficial:* *"El estado del usuario {username} ha sido actualizado correctamente a {nuevo_estado}."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-001`  
  *Texto oficial:* *"¿Está seguro de que desea {activar/desactivar} al usuario {username}? Los cambios impactarán sus sesiones activas."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-ERR-001`: *"No se pudo recuperar la lista de usuarios. Error de comunicación con el servicio de identidades."*
  - `MSG-ERR-002`: *"El usuario seleccionado no cuenta con un archivo de firma registrado para descargar."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Legacy de Mantenimiento de Usuarios
* **Archivo local:** `assets/bandeja_gestion_usuarios.png`
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):** Grilla interactiva con búsqueda superior reactiva, selector de paginación y columnas con botones de acción rápida por registro.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_usuarios @administracion_usuarios
Característica: Bandeja de Administración de Usuarios, Filtros Avanzados y Cambio de Estado

  @smoke @happy_path
  Escenario: Carga y filtrado de usuarios por perfil y estado
    Dado que un administrador de seguridad accede a la bandeja de Mantenimiento de Usuarios
    Cuando filtra por el perfil "GESTOR DE OBRA" y estado "ACTIVO"
    Entonces el sistema renderiza la lista de usuarios coincidentes con sus atributos de sesión y contrata

  @happy_path
  Escenario: Inactivación controlada de sesión de usuario
    Dado un usuario en estado "ACTIVO"
    Cuando el administrador selecciona desactivar al usuario y confirma en MSG-CNF-001
    Entonces el sistema actualiza el estado a "INACTIVO" e inhabilita sus credenciales de acceso
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 160 (`HL-134` / `HU-USR-001`)
- **Jira / Requerimiento:** `REQ-IAM-001 / HU-USR-001`
