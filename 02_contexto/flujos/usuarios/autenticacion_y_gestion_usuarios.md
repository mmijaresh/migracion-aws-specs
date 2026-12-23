---
flow_id: FLUJO-USR-AUTENTICACION
name: "Flujo Oficial de Autenticación, Gestión de Sesiones y Acceso de Usuarios (Shared Kernel)"
domain: usuarios
application: HubLean / IAM Security Service
version: 2.0.0
status: APPROVED
participants:
  - Usuario Solicitante (Gestor Integratel / EECC / GETEC / Firmante / Consultor)
  - Amazon Cognito + Microsoft Entra ID (AuthN Federada)
  - ng-gesosis-shell (App Shell OIDC/PKCE)
  - ms-genesis-security (AuthZ y Alta JIT)
  - API Gateway / Microservicios Target (Fija / Más Despliegue / Sites / Pangea / Ticketera)
  - Administrador de Seguridad IAM
applicable_business_rules:
  - RN-GLO-002
  - RN-USR-006
related_stories:
  - HU-USR-001
  - HU-USR-003
  - HU-USR-006
  - HU-USR-007
  - HU-USR-008
obsolete_stories:
  - HU-USR-002
---

# Flujo Oficial de Autenticación, Gestión de Sesiones y Acceso de Usuarios (Shared Kernel)

> **Identificador del Flujo:** `FLUJO-USR-AUTENTICACION`  
> **Dominio de Negocio:** `usuarios` (Shared Kernel Transversal)  
> **Sistema Orquestador:** `HubLean IAM Service` / `API Gateway Cloud`  
> **Fuente Oficial:** `01_glosario/dominios/usuarios.md` y Arquitectura IAM Cloud Target

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la secuencia funcional estandarizada para la autenticación de identidades, emisión de tokens de seguridad OAuth2/JWT, selección de perfiles de negocio (Fija, Más Despliegue, Sites Inventory), control de sesión y administración de roles RBAC en la arquitectura target de microservicios.

### 1.2 Alcance
Aplica transversalmente a todos los actores del sistema (**Gestores Integratel**, **Empresas Colaboradoras - EECC**, **Personal de GETEC**, **Firmantes Digitales**, **Torreros** y **Administradores de Seguridad**) en todas las plataformas y módulos de la solución target.

---

## 2. Swimlanes y Actores Participantes (Arquitectura Target Cognito + Entra ID + Alta JIT)

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario (Integratel / EECC)
    participant SHELL as ng-gesosis-shell (OIDC/PKCE)
    participant COG as Amazon Cognito + Entra ID
    participant SEC as ms-genesis-security
    participant MS as Microservicios Dominio (x5)

    Note over U, COG: FASE 1: Autenticación Federada (AuthN)
    U->>SHELL: 1. Accede a GESOSIS
    SHELL->>COG: 2. Redirige a Login OIDC / PKCE
    COG-->>SHELL: 3. Retorna JWT Cognito (claim subject configurable, ej. preferred_username)

    Note over SHELL, SEC: FASE 2: Alta JIT y Perfil de Sesión (AuthZ)
    SHELL->>SEC: 4. GET /security/v1/me/session (Bearer JWT + 4 headers UNICA)
    SEC->>SEC: 5. Extrae external_subject y busca en security.usuarios
    alt Usuario no existe (Primer Ingreso - Alta JIT)
        SEC->>SEC: 6a. Registra usuario ACTIVO sin roles ni EECC (idempotente)
        SEC-->>SHELL: 7a. 200 OK (roles: [], scopes: [], authorizedModules: [])
        SHELL-->>U: 8a. Redirige a /sin-permisos (pendiente de asignación)
    else Usuario existe y está INACTIVO
        SEC-->>SHELL: 7b. 403 Forbidden (SVC1013 - Cuenta Inactiva)
    else Usuario ACTIVO con roles asignados
        SEC-->>SHELL: 7c. 200 OK (userId, tenant, operationalAttributes, roles[], scopes[], authorizedModules[])
        SHELL-->>U: 8c. Navega a /welcome y habilita MFEs autorizados
    end

    Note over MS, SEC: FASE 3: Autorización en Microservicios de Dominio (Acuerdo A-6)
    U->>MS: 9. Invoca API de dominio (Bearer JWT + UNICA-*)
    MS->>MS: 10. Valida firma JWKS Cognito y extrae external_subject
    MS->>SEC: 11. GET /security/v1/authz/users/{username}/permissions (si caché Caffeine 60s expiró)
    SEC-->>MS: 12. Retorna tenant (eeccId), roles[], scopes[], active
    MS-->>U: 13. Ejecuta operación autorizada o deniega (403)
```

---

## 3. Diagrama de Flujo de Proceso de Negocio (Alta JIT y Control de Acceso)

```mermaid
flowchart TD
    A(["🟢 Inicio: Usuario accede a ng-gesosis-shell"]) --> B["Autenticación OIDC/PKCE en Amazon Cognito / Entra ID"]
    B --> C{"¿JWT Válido?"}
    C -- "NO" --> END1(["🔴 Fin: Acceso Denegado 401"])
    C -- "SÍ" --> D["Shell invoca GET /security/v1/me/session"]
    D --> E{"¿Existe external_subject en security.usuarios?"}
    E -- "NO (Primer Ingreso)" --> F["Alta JIT Idempotente: Estado ACTIVO, eeccId = NULL, roles = []"]
    F --> G["Retorna Perfil Vacío"]
    G --> H["Shell redirige a /sin-permisos"]
    H --> END2(["🟡 En espera de asignación por Administrador"])
    E -- "SÍ" --> I{"¿Estado es ACTIVO?"}
    I -- "NO (INACTIVO)" --> J["Retorna 403 Cuenta Inactiva"]
    J --> END1
    I -- "SÍ" --> K{"¿Tiene al menos 1 Rol asignado?"}
    K -- "NO" --> H
    K -- "SÍ" --> L["Retorna Perfil Completo: tenant, operationalAttributes, roles, scopes, authorizedModules"]
    L --> M["Shell navega a /welcome y habilita MFEs autorizados"]
    M --> END3(["🟢 Fin: Sesión Iniciada"])
```

---

## 4. Descripción Detallada de las Fases del Proceso

### 4.1 Fase 1: Ingesta de Credenciales y Autenticación Principal
1. El usuario ingresa su identificador único de acceso (`Username`, sanitizado en minúsculas) y contraseña secreta.
2. El **Servicio IAM Target** evalúa:
   - Estado de la cuenta (`ACTIVO`, `INACTIVO`, `BLOQUEADO`).
   - Contador de intentos fallidos acumulados.
   - Coincidencia de la clave ingresada mediante cifrado seguro.
3. **Control de Intentos Fallidos:**
   - Tras 5 intentos fallidos consecutivos, la cuenta conmuta automáticamente al estado `BLOQUEADO` y requiere desbloqueo por un **Administrador de Seguridad IAM**.

### 4.2 Fase 2: Selección de Contexto Operativo y Emisión de Token OAuth2/JWT
1. Al autenticar la identidad, el sistema evalúa la matriz RBAC del usuario:
   - **Perfil Fija:** Capacidades de obra de red fija (Itemplan, Cotización, Liquidación, VR, Firmas Digitales).
   - **Perfil Más Despliegue:** Capacidades de orquestación masiva y campañas móviles.
   - **Perfil Sites Inventory:** Requerimientos de Baja, Reubicación y B&S.
2. Si el usuario cuenta con atribuciones en múltiples dominios o perfiles, el sistema solicita la selección explícita del perfil de trabajo y la **Jefatura Territorial** operativa (de entre las 17 Jefaturas oficiales).
3. El **Servicio IAM** firma electrónicamente un Token de Acceso JWT que incluye:
   - Identidad (`Username`).
   - Roles RBAC autorizados.
   - Scopes de permisos atómicos (ej: `fija:itemplan:create`, `despliegue:lote:manage`).
   - Empresa Colaboradora (EECC) asignada (cumpliendo la regla de EECC Unitaria).
   - Nivel de Validación Presupuestal (`Ninguno`, `Nivel 1`, `Nivel 2`).
   - Rol de Firma Digital (`Rol 1 Gerente`, `Rol 2 Jefe TDP`, `Rol 3 Jefe EECC`, `Rol 4 Supervisor`).

### 4.3 Fase 3: Gestión de Sesión y Control de Inactividad
1. El cliente frontal inyecta la cabecera `Authorization: Bearer <token>` en todas las llamadas hacia el **API Gateway**.
2. Cada microservicio verifica de forma autónoma la validez y los scopes del token JWT sin consultar la base de datos de usuarios.
3. **Renovación Transparente (Refresh Token):** Antes de la expiración del token de acceso, el cliente solicita su renovación transparente.
4. **Cierre de Sesión (Logout):** El usuario puede cerrar sesión explícitamente o el sistema finalizará el token por inactividad prolongada.

---

## 5. Matriz de Estados de Cuenta de Usuario

| ID | Nombre de Estado | Descripción Operativa | Transiciones Permitidas |
| :-: | :--- | :--- | :--- |
| **1** | `ACTIVO` | Usuario habilitado para iniciar sesión y consumir servicios autorizados. | `INACTIVO`, `BLOQUEADO` |
| **2** | `INACTIVO` | Cuenta deshabilitada administrativamente. Deniega todo intento de inicio de sesión. | `ACTIVO` |
| **3** | `BLOQUEADO` | Cuenta suspendida automáticamente por superar el límite de intentos fallidos. | `ACTIVO` |
| **4** | `PENDIENTE_CLAVE` | Registro inicial de usuario que requiere primer cambio de contraseña obligatorio. | `ACTIVO` |

---

## 6. Integración con Historias de Usuario

Este flujo de proceso es la referencia obligatoria para los entregables del módulo de seguridad e identidad (`ms-genesis-security` y `ng-gesosis-shell`):
- 📄 **`HU-USR-006`**: Login Federado Cognito/Entra ID, Alta JIT Idempotente y Endpoint Interno de Autorización (`GET /security/v1/authz/users/{username}/permissions`).
- 📄 **`HU-USR-007`**: Perfil de Sesión Post-Login (`GET /security/v1/me/session`) y Despacho de División Operativa (`/welcome`).
- 📄 **`HU-USR-008`**: Menú Dinámico por Rol, Habilitación de Microfrontends y Pantalla Controlada `/sin-permisos`.
- 📄 **`HU-USR-001` / `HU-USR-003` / `HU-USR-004` / `HU-USR-005`**: Administración de Usuarios, EECC Unitaria, Firma Digital y Perfiles por Dominio.
- 🚫 **`HU-USR-002`**: Marcada como **OBSOLETA / REEMPLAZADA** por la delegación de contraseñas a Amazon Cognito + Entra ID.
