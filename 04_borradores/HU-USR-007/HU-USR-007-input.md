---
id: "HU-USR-007"
title: "HU - Selección de División e Interfaz Intermedia Post-Login (Gestión Presupuestal)"
epic: "HL-134"
domain: "usuarios"
bounded_context: "iam_security"
parent_flow: "02_contexto/flujos/usuarios/despacho_paneles_post_login.md"
parent_draft: null
child_drafts: []
sibling_stories: []
shared_dependencies:
  - "auth_jwt"
  - "rbac_service"
prerequisites:
  - "Usuario registrado en repositorio de identidades IAM"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-006"
status: "Draft"
priority: "Critical"
---

# Historia de Usuario: Selección de División e Interfaz Intermedia Post-Login (Gestión Presupuestal)

## 1. Declaración Funcional (INVEST)
**Como** Usuario del Sistema (Gestor Integratel / EECC / GETEC / Firmante),  
**Quiero** acceder a la capacidad de selección de división e interfaz intermedia post-login (`HU-USR-007`),  
**Para** garantizar la autenticación segura, la emisión de tokens JWT, la selección de roles RBAC y el enrutamiento correcto hacia los paneles de negocio.

---

## 2. Contexto Operativo y Flujo de Trabajo
* **Sistema Orquestador:** Integratel IAM Service / Security Gateway  
* **Flujo Origen:** [`02_contexto/flujos/usuarios/despacho_paneles_post_login.md`](../../02_contexto/flujos/usuarios/despacho_paneles_post_login.md)  
* **Paso Previo:** Usuario autenticado con token JWT válido que accede a `/division`.  
* **Paso Posterior:** Redirección autorizada a la consola de destino según selección de entorno.

---

## 3. Matriz Estructurada de Componentes UI y Campos

| Componente UI / Campo | Tipo de Control | Obligatoriedad | Descripción y Regla de Negocio |
| :--- | :--- | :---: | :--- |
| `usernameSession` | Campo Texto | Mandatorio | Identificador de usuario o correo corporativo. |
| Selector de División | Radio Buttons / Tiles | Mandatorio (post-login) | Permite elegir entre `Gestión Presupuestal` y `PlanObra 2.0 Operativo`. Nota: este selector corresponde a la interfaz post-login; no pertenece al formulario de autenticación inicial. |
| Menú Desplegable | Nav-Menu Dinámico | Lectura | Opciones de menú renderizadas por `Lib_utils` según rol activo. |

---

## 4. Reglas de Negocio Aplicables
* `RN-GLO-001`: Control de Acceso y Autorización RBAC.
* `RN-GLO-006`: Expiración de Token JWT y Cierre de Sesión por Inactividad.

---

## 5. Mensajería Oficial del Sistema
* `MSG-USR-001`: *"Autenticación exitosa. Redirigiendo al selector de división..."*
* `MSG-USR-002`: *"Credenciales inválidas o cuenta temporalmente bloqueada."*

---

## 6. Referencias Visuales y Auditoría de Brechas
* ✅ `[Dato Entregado]`: Especificación de flujo homologada en `02_contexto/flujos/usuarios/despacho_paneles_post_login.md`.

---

## 7. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@smoke @post_login
Escenario: Usuario autenticado accede al selector de división y navega a Gestión Presupuestal
  Dado que el usuario ha iniciado sesión y posee un token JWT válido con roles y scopes
  Y el usuario navega a `/division`
  Cuando el sistema carga la pantalla intermedia de selección
  Entonces el sistema muestra las tarjetas de entorno habilitadas según permisos (p. ej. Gestión Presupuestal, Gestión de Obras)
  Y si el usuario selecciona "Gestión Presupuestal" el sistema redirige a `/welcome_hublean`
  Y el router carga los módulos autorizados para el usuario

@validation
Escenario: Opciones deshabilitadas por falta de permisos
  Dado que el usuario carece del permiso `permisoHublean`
  Cuando accede a `/division`
  Entonces la tarjeta "Gestión Presupuestal" aparece deshabilitada o no visible

@negative
Escenario: Usuario no autenticado intenta acceder a `/division`
  Dado que el usuario no posee token JWT válido
  Cuando intenta navegar a `/division`
  Entonces el router redirige al usuario a la pantalla de login
``` 
