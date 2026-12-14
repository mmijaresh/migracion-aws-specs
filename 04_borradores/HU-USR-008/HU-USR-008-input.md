---
id: HU-USR-008
title: Menú Dinámico por Rol, Carga de Microfrontends y Pantalla Controlada Sin Permisos
epic: Gestión de Identidad y Seguridad Base (HL-134)
domain: usuarios
bounded_context: security
shared_dependencies:
  - app_shell
prerequisites:
  - HU-USR-006
  - HU-USR-007
applicable_business_rules:
  - RN-GLO-002
status: Draft
priority: Critical
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento: HU-USR-008

> **Estado del Documento:** Borrador Funcional Formalizado (MVP Etapa 0 — Security)  
> **Dominio:** `usuarios` / `security` (Shared Kernel Transversal)  
> **Fecha de Formalización:** 2026-12-11  
> **Flujo de Referencia:** [`despacho_paneles_post_login.md`](../../02_contexto/flujos/usuarios/despacho_paneles_post_login.md)

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-USR-008`
- **Título de la Historia:** Menú Dinámico por Rol, Carga de Microfrontends y Pantalla Controlada Sin Permisos
- **Sistema Origen / Target:** App Shell (`ng-gesosis-shell`)
- **Módulo Funcional:** IAM / Navegación y Gobierno de Acceso Frontend
- **Rol de Usuario (Como):** Usuario General autenticado (con roles asignados o recién auto-aprovisionado vía Alta JIT)
- **Acción / Necesidad (Quiero):** Visualizar únicamente las opciones de menú y módulos de negocio autorizados para mis roles vigentes, o ser dirigido a una pantalla informativa controlada (`/sin-permisos`) si acabo de ingresar por primera vez y aún no tengo perfiles asignados.
- **Valor / Beneficio (Para):** Garantizar una experiencia de navegación segura, evitar errores de acceso o pantallas rotas en usuarios nuevos (Alta JIT) y habilitar la carga modular de los 6 microfrontends de dominio.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la arquitectura de microfrontends de GESOSIS, `ng-gesosis-shell` actúa como host único que orquesta la navegación hacia los 6 dominios (`security`, `sitesinventory`, `pangea`, `ticketera`, `fija`, `masdespliegue`). Cuando un usuario corporativo ingresa por primera vez, el Alta JIT (`HU-USR-006`) lo registra sin roles hasta que un Administrador le asigne su perfil y EECC.
- **Paso previo en la operación (✅ Entregado):**  
  El shell obtiene el perfil de sesión del usuario autenticado (`HU-USR-007`).
- **Paso posterior en la operación (✅ Entregado):**  
  El usuario navega hacia el módulo autorizado seleccionado o, en caso de no tener roles, cierra sesión o espera la asignación administrativa.
- **Premisa de Estado Operativo:**  
  Si la lista de roles del perfil de sesión está vacía (`roles.length === 0`), cualquier intento de navegar a rutas de negocio debe redirigir a `/sin-permisos`.

---

## 3. Comportamiento de Pantalla y Matriz de Controles

| Componente / Ruta | Tipo de Control | ¿Obligatorio? | Comportamiento Esperado | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Menú y Tarjetas Dinámicas (`/welcome` y Workspace)** | Tarjetas / Navegación | **Sí** | Se construye dinámicamente a partir de los módulos autorizados (`authorizedModules`) recibidos en el perfil de sesión (`HU-USR-007`). | ✅ Definido |
| **Guard de Rutas de Negocio (`moduleScopeGuard`)** | Control de Navegación | **Sí** | Verifica que el usuario esté autenticado, cuente con acceso al módulo y tenga el scope requerido antes de cargar el microfrontend remoto; en caso contrario redirige a `/forbidden`. | ✅ Definido |
| **Enlace a Microfrontends (6 dominios)** | Carga Remota | **Sí** | Habilita la carga bajo demanda de los módulos `/sites-inventory`, `/pangea`, `/ticketera`, `/fija`, `/despliegue` y `/security`. | ✅ Definido |
| **Pantalla `/sin-permisos`** | Vista Informativa | **Sí** | Se muestra cuando `roles` está vacío (Alta JIT). Muestra mensaje claro de espera de asignación de perfil y botón para cerrar sesión. | ✅ Definido |
| **Botón Cerrar Sesión** | Acción de Sesión | **Sí** | Disponible tanto en el shell autenticado como en `/sin-permisos` para finalizar la sesión en Cognito y limpiar el estado local. | ✅ Definido |

> 🚫 **Fuera de Alcance para esta HU:** Implementación interna de pantallas de cada microfrontend de dominio y edición administrativa de opciones de menú.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo** | Ninguna ruta operativa de dominio puede accederse sin sesión autenticada y rol activo habilitado. | ✅ Validado |

---

## 5. Mensajería Esperada

- **Mensaje en `/sin-permisos`:** *"Usuario autenticado correctamente, pendiente de asignación de perfil y Empresa Colaboradora por el Administrador de Seguridad."*
- **Acceso Denegado a Ruta No Autorizada:** *"No cuenta con permisos habilitados para acceder al módulo solicitado."*

---

## 6. Referencias y Evidencias

* **Flujo Oficial:** [`despacho_paneles_post_login.md`](../../02_contexto/flujos/usuarios/despacho_paneles_post_login.md)
* **Glosario SSOT:** [`usuarios.md`](../../01_glosario/dominios/usuarios.md)
