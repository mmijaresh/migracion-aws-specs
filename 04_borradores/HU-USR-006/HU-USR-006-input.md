---
id: "HU-USR-006"
title: "HU - Autenticación (OAuth2/JWT) y Gestión de Perfiles IAM"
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
**Quiero** acceder a la capacidad de autenticación (OAuth2/JWT) y gestión de perfiles IAM (`HU-USR-006`),  
**Para** garantizar la autenticación segura, la emisión de tokens JWT, la selección de roles RBAC y el enrutamiento correcto hacia los paneles de negocio.

---

## 2. Contexto Operativo y Flujo de Trabajo
* **Sistema Orquestador:** Integratel IAM Service / Security Gateway  
* **Flujo Origen:** [`02_contexto/flujos/usuarios/autenticacion_y_gestion_usuarios.md`](../../02_contexto/flujos/usuarios/autenticacion_y_gestion_usuarios.md)  
* **Paso Previo:** Ingreso a la URL principal del sistema o petición de cambio de contexto.  
* **Paso Posterior:** Redirección autorizada a la consola de destino con token JWT válido.

---

## 3. Matriz Estructurada de Componentes UI y Campos

| Componente UI / Campo | Tipo de Control | Obligatoriedad | Descripción y Regla de Negocio |
| :--- | :--- | :---: | :--- |
| `usernameSession` | Campo Texto | Mandatorio | Identificador de usuario o correo corporativo. |
| `password` | Campo Password | Mandatorio | Campo de entrada (tipo password). La verificación se delega al proveedor de identidades (Cognito / AD). No se almacena contraseña en cliente; transmitir por TLS. |
| Selector de División | Radio Buttons / Tiles | Post-login / Opcional | Nota: la selección de división es una pantalla post-login (interfaz de despacho). NO debe mostrarse en el formulario de autenticación inicial. En este HU se define la autenticación; el despacho post-login se cubre en `HU-USR-007`. |
| Menú Desplegable | Nav-Menu Dinámico | Lectura | Opciones de menú renderizadas por `Lib_utils` según rol activo. |

---

> Nota de alcance e integración (importante):

* Este HU cubre el proceso de autenticación y emisión de tokens. La selección de división/escritorios es un paso posterior al login y se documenta en `HU-USR-007` (despacho post-login).
* El sistema usará Amazon Cognito (User Pools) para usuarios externos y SSO federado contra Active Directory (AD Integratel) para usuarios internos. Las referencias a nombres legacy como "HubLean" se normalizaron a "Gestión Presupuestal" para evitar acoplamiento a nombres heredados.
* Relevancia de "Genesis" / componentes legacy: se consideran placeholders en esta especificación hasta que se disponga de acceso e información del equipo que gestiona Genesis (Stringbot). Mantener solo los cambios mínimos necesarios y comentar referencias legacy como placeholder hasta integración.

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

## 8. Dependencias e Integración

Este HU depende de la infraestructura de identidad y del mapeo de claims/roles para el correcto funcionamiento. Acciones requeridas antes de desarrollo/QA:

- [ ] Configurar **Amazon Cognito User Pool** para usuarios externos (crear App Client y callback URLs).
- [ ] Definir y documentar el **mapping claim -> role** (claims en JWT ↔ roles RBAC del sistema).
- [ ] Configurar **SSO federado** contra Active Directory (AD Integratel) para usuarios internos (SAML/OIDC o similar).
- [ ] Asegurar transporte seguro (TLS) y políticas de no-persistencia de contraseñas en cliente.
- [ ] Definir endpoint de validación de tokens y contrato de respuesta (claims esperados: roles, eecc, perfil, jefatura).
- [ ] Documentar temporizadores/expiraciones de tokens y políticas de refresh token para sesiones largas.

> Nota: referencias a componentes legacy (Genesis / Stringbot) se mantienen como placeholders hasta que el equipo de integración provea endpoints/credenciales. No bloquear desarrollo por placeholders; instrumentar adaptadores si fuera necesario.

---

## 9. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@smoke @happy_path
Escenario: Autenticación e emisión de token JWT
  Dado que el usuario no está autenticado
  Y el usuario tiene credenciales válidas en el proveedor de identidades
  Cuando envía sus credenciales al endpoint de autenticación
  Entonces el sistema valida la identidad contra el proveedor (Cognito/AD)
  Y emite un token JWT con claims y roles
  Y redirige al usuario a la pantalla de despacho post-login (/division)

@negative
Escenario: Credenciales inválidas
  Dado que el usuario introduce credenciales inválidas
  Cuando intenta autenticarse
  Entonces el sistema devuelve error de credenciales inválidas y registra el intento fallido

@negative @security
Escenario: Intento de autenticación sin TLS
  Dado que la petición de autenticación no usa HTTPS
  Cuando el cliente intenta enviar credenciales
  Entonces el servidor rechaza la petición y devuelve código de error por inseguridad de transporte
```
