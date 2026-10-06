---
id: "HU-USR-008"
title: "HU - Menú Dinámico y Panel Administrativo (Gestión Presupuestal)"
epic: "HL-134"
domain: "usuarios"
bounded_context: "iam_security"
parent_flow: "02_contexto/flujos/usuarios/panel_administrativo_hublean.md"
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

# Historia de Usuario: Menú Dinámico y Panel Administrativo (Gestión Presupuestal)

## 1. Declaración Funcional (INVEST)
**Como** Usuario del Sistema (Gestor Integratel / EECC / GETEC / Firmante),  
**Quiero** acceder a la capacidad de menú dinámico y panel administrativo de Gestión Presupuestal (`HU-USR-008`),  
**Para** garantizar la autenticación segura, la emisión de tokens JWT, la selección de roles RBAC y el enrutamiento correcto hacia los paneles de negocio.

---

## 2. Contexto Operativo y Flujo de Trabajo
* **Sistema Orquestador:** Integratel IAM Service / Security Gateway  
* **Flujo Origen:** [`02_contexto/flujos/usuarios/panel_administrativo_hublean.md`](../../02_contexto/flujos/usuarios/panel_administrativo_hublean.md)  
* **Paso Previo:** Ingreso a la URL principal del sistema o petición de cambio de contexto.  
* **Paso Posterior:** Redirección autorizada a la consola de destino con token JWT válido.

---

## 3. Matriz Estructurada de Componentes UI y Campos

| Componente UI / Campo | Tipo de Control | Obligatoriedad | Descripción y Regla de Negocio |
| :--- | :--- | :---: | :--- |
| `usernameSession` | Campo Texto | Mandatorio | Identificador de usuario o correo corporativo. |
| `password` | Campo Password | Mandatorio | Campo de entrada (tipo password). La verificación se delega al proveedor de identidades (Cognito / AD). No se almacena contraseña en cliente. |
| Selector de División | Radio Buttons / Tiles | Post-login / Mandatorio | Permite elegir entre `Gestión Presupuestal` y `PlanObra 2.0 Operativo`. Nota: la selección es un paso post-login; NO debe mostrarse en el formulario de autenticación inicial (placeholder hasta integración SSO/Cognito). |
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
* ✅ `[Dato Entregado]`: Especificación de flujo homologada en `02_contexto/flujos/usuarios/panel_administrativo_hublean.md`.

---

## 7. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@smoke @menu_render
Escenario: Renderizado del menú dinámico para usuario con roles adecuados
  Dado que el usuario tiene un token JWT con roles y scopes válidos
  Y ha sido redirigido al Panel Administrativo (`/getBienvenidoHublean`)
  Cuando la vista solicita el árbol de menú al servicio RBAC (Lib_utils / Menu Service)
  Entonces el servicio devuelve un árbol de menú filtrado por roles
  Y la UI renderiza las macro-categorías (Dashboard, Firma Digital, Mantenimiento, Support) visibles sólo para los roles permitidos

@navigation
Escenario: Navegación a un módulo desde el menú
  Dado que la UI muestra la opción "Firma Digital Capex" y el usuario tiene `ROLE_FIRMANTE_CAPEX`
  Cuando el usuario selecciona la opción
  Entonces el sistema redirige a la ruta del módulo y carga los componentes autorizados
```
