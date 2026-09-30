---
id: "HU-USR-006"
title: "HU - Autenticación OAuth2/JWT y Selección de Perfil IAM"
epic: "HL-134"
domain: "usuarios"
bounded_context: "iam_security"
parent_flow: "02_contexto/flujos/usuarios/autenticacion_y_gestion_usuarios.md"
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

# Historia de Usuario: Autenticación OAuth2/JWT y Selección de Perfil IAM

## 1. Declaración Funcional (INVEST)
**Como** Usuario del Sistema (Gestor Integratel / EECC / GETEC / Firmante),  
**Quiero** acceder a la capacidad de autenticación oauth2/jwt y selección de perfil iam (`HU-USR-006`),  
**Para** garantizar la autenticación segura, la emisión de tokens JWT, la selección de roles RBAC y el enrutamiento correcto hacia los paneles de negocio.

---

## 2. Contexto Operativo y Flujo de Trabajo
* **Sistema Orquestador:** HubLean IAM Service / Security Gateway  
* **Flujo Origen:** [`02_contexto/flujos/usuarios/autenticacion_y_gestion_usuarios.md`](../../02_contexto/flujos/usuarios/autenticacion_y_gestion_usuarios.md)  
* **Paso Previo:** Ingreso a la URL principal del sistema o petición de cambio de contexto.  
* **Paso Posterior:** Redirección autorizada a la consola de destino con token JWT válido.

---

## 3. Matriz Estructurada de Componentes UI y Campos

| Componente UI / Campo | Tipo de Control | Obligatoriedad | Descripción y Regla de Negocio |
| :--- | :--- | :---: | :--- |
| `usernameSession` | Campo Texto | Mandatorio | Identificador de usuario o correo corporativo. |
| `passw` | Campo Password | Mandatorio | Contraseña encriptada para validación transaccional. |
| Selector de División | Radio Buttons / Tiles | Mandatorio | Permite elegir entre `HubLean Presupuestal` y `PlanObra 2.0 Operativo`. |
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
* ✅ `[Dato Entregado]`: Especificación de flujo homologada en `02_contexto/flujos/usuarios/autenticacion_y_gestion_usuarios.md`.

---

## 7. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@smoke @happy_path
Escenario: Autenticación e ingreso exitoso
  Dado que el usuario ingresa sus credenciales válidas
  Cuando presiona el botón de inicio de sesión
  Entonces el sistema valida la identidad, emite el token JWT y redirige a la selección de división

@validation
Escenario: Intento de ingreso con credenciales incorrectas
  Dado que el usuario ingresa una contraseña errónea
  Cuando intenta autenticarse
  Entonces el sistema muestra el mensaje de credenciales inválidas e incrementa el contador de fallos

@negative
Escenario: Acceso directo a consola sin token de sesión
  Dado que un usuario no autenticado intenta ingresar a una ruta protegida
  Cuando invoca la URL directamente en el navegador
  Entonces el sistema intercepta la petición mediante Guard y redirige a la pantalla de login
```
