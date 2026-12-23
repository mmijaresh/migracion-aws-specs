---
id: HU-USR-007
title: Perfil de Sesión Post-Login y Despacho de División Operativa
epic: Gestión de Identidad y Seguridad Base (HL-134)
domain: usuarios
bounded_context: security
shared_dependencies:
  - cognito_entra_id
prerequisites:
  - HU-USR-006
applicable_business_rules:
  - RN-GLO-002
  - RN-USR-006
status: Draft
priority: Critical
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento: HU-USR-007

> **Estado del Documento:** Borrador Funcional Formalizado (MVP Etapa 0 — Security)  
> **Dominio:** `usuarios` / `security` (Shared Kernel Transversal)  
> **Fecha de Formalización:** 2026-12-11  
> **Flujo de Referencia:** [`despacho_paneles_post_login.md`](../../02_contexto/flujos/usuarios/despacho_paneles_post_login.md)

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-USR-007`
- **Título de la Historia:** Perfil de Sesión Post-Login y Despacho de División Operativa
- **Sistema Origen / Target:** Nuevo módulo de Sesión en `ng-gesosis-shell` (ruta **`/welcome`**) + `ms-genesis-security` (`GET /security/v1/me/session`, reemplaza `/division` legacy)
- **Módulo Funcional:** IAM / Sesión Post-Login
- **Rol de Usuario (Como):** Usuario General autenticado (Gestor Integratel / EECC / GETEC / Firmante / Consultor)
- **Acción / Necesidad (Quiero):** Que al completar mi inicio de sesión en Cognito, la aplicación obtenga automáticamente mi perfil completo de sesión (identidad, Empresa Colaboradora asignada, atributos operativos, roles, scopes, contadores resumen y módulos autorizados) para presentarme el selector de división o módulos en **`/welcome`**.
- **Valor / Beneficio (Para):** Disponer de un contexto de sesión unificado y seguro desde el primer instante tras el login, habilitando únicamente las divisiones y módulos que corresponden a mis atribuciones.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Tras autenticarse con Cognito/Entra ID, el frontend (`ng-gesosis-shell`) necesita hidratar el estado de sesión del usuario sin depender de sesiones de servidor tradicionales ni cookies heredadas.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario completa el login federado en Amazon Cognito y el frontend recibe el token de acceso (`HU-USR-006`).
- **Paso posterior en la operación (✅ Entregado):**  
  Con el perfil de sesión cargado, si el usuario tiene roles asignados se renderiza el menú dinámico y el despacho hacia los microfrontends autorizados (`HU-USR-008`); si no tiene roles asignados aún (Alta JIT), se muestra la pantalla informativa de espera de permisos.
- **Premisa de Estado Operativo:**  
  Solo los usuarios en estado `ACTIVO` reciben su perfil de sesión completo. Un usuario recién auto-aprovisionado recibe listas vacías de roles, scopes, jefaturas y menú.

---

## 3. Comportamiento Funcional y Matriz de Datos de Sesión

| Dato de Sesión | Tipo Funcional | ¿Obligatorio? | Comportamiento Esperado | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Identificador de Usuario** | Texto / Identificador | **Sí** | Identificador interno único del usuario en GESOSIS. | ✅ Definido |
| **Identificador Externo / Usuario** | Texto | **Sí** | Nombre de usuario y correo corporativo provenientes del proveedor de identidad. | ✅ Definido |
| **Empresa Colaboradora (EECC)** | Objeto / Identificador | No (en JIT) | Empresa colaboradora única asignada al usuario (`null` mientras esté pendiente de asignación administrativa). | ✅ Definido |
| **Roles y Scopes** | Listas de Texto | **Sí** | Conjunto de roles institucionales (`ROLE_*`) y permisos granulares activos. | ✅ Definido |
| **Jefaturas Territoriales** | Lista de Códigos | **Sí** | Lista de jefaturas territoriales asignadas (del catálogo oficial de 17 jefaturas). | ✅ Definido |
| **Opciones de Menú / Módulos Autorizados** | Tarjetas de Módulos (`authorizedModules`) | **Sí** | Lista de módulos habilitados (`sites-inventory`, `fija`, `despliegue`, `pangea`, `ticketera`, `security`) con sus rutas y accesos rápidos (`chips`). | ✅ Definido |
| **Contadores Resumen** | Indicadores de Cabecera | No | Muestra contadores rápidos de notificaciones, tickets abiertos y validaciones pendientes en `/welcome`. | ✅ Definido |
| **Despacho de División (`/welcome`)** | Selector Post-Login | **Sí** | Presenta las tarjetas de módulos autorizados en `/welcome` y navega hacia el microfrontend seleccionado. | ✅ Definido |

> 🚫 **Fuera de Alcance para esta HU:** Administración de usuarios y asignación de roles (`HU-USR-001`, `HU-USR-003`), validación de permisos dentro de cada microservicio de dominio (`HU-USR-006`) y pantalla detallada `/sin-permisos` (`HU-USR-008`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo** | La consulta del perfil de sesión exige token JWT válido y estado de usuario `ACTIVO`. | ✅ Validado |
| **`RN-USR-006`** | **EECC Unitaria** | El perfil de sesión expone como máximo una única Empresa Colaboradora asociada al usuario. | ✅ Validado |

---

## 5. Mensajería Esperada

- **Sesión Inválida o Expirada:** *"Su sesión no es válida o ha expirado. Será redirigido al inicio de sesión."*
- **Cuenta Inactiva:** *"Su usuario se encuentra inactivo. Comuníquese con el Administrador de Seguridad."*

---

## 6. Referencias y Evidencias

* **Flujo Oficial:** [`despacho_paneles_post_login.md`](../../02_contexto/flujos/usuarios/despacho_paneles_post_login.md)
* **Glosario SSOT:** [`usuarios.md`](../../01_glosario/dominios/usuarios.md)
