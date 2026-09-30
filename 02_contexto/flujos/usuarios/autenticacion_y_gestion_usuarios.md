---
flow_id: FLUJO-USR-AUTENTICACION
name: "Flujo Oficial de Autenticación, Gestión de Sesiones y Acceso de Usuarios (Shared Kernel)"
domain: usuarios
application: HubLean / IAM Security Service
version: 1.0.0
status: APROBADO
participants:
  - Usuario Solicitante (Gestor Integratel / EECC / GETEC / Firmante / Consultor)
  - Servicio IAM / Identity Provider (HubLean IAM Target)
  - API Gateway / Microservicios Target (Fija / Más Despliegue / Sites)
  - Administrador de Seguridad IAM
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-006
related_stories:
  - HU-USR-001
  - HU-USR-002

child_stories:
  - "HU-USR-006"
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

## 2. Swimlanes y Actores Participantes

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario (Gestor / EECC)
    participant IAM as Servicio IAM (Security Target)
    participant GW as API Gateway / Microservicios
    actor ADMIN as Administrador IAM

    Note over U, IAM: FASE 1: Autenticación de Credenciales
    U->>IAM: 1. Ingresa Username y Contraseña
    IAM->>IAM: 2. Valida credenciales, estado de cuenta y bloqueo
    alt Credenciales Inválidas o Cuenta Bloqueada
        IAM-->>U: 3a. Notifica error y registra intento fallido
    else Autenticación Exitosa
        IAM-->>U: 3b. Confirma identidad y lista perfiles activos
    end

    Note over U, IAM: FASE 2: Selección de Perfil y Emisión JWT
    alt Múltiples Perfiles Asignados
        U->>IAM: 4. Selecciona Perfil Operativo y Jefatura Territorial
    else Perfil Único Asignado
        IAM->>IAM: 4. Asigna perfil activo por defecto
    end
    IAM->>IAM: 5. Genera Token OAuth2/JWT con Scopes RBAC
    IAM-->>U: 6. Retorna Token de Acceso y Refresh Token

    Note over U, GW: FASE 3: Consumo Autorizado y Gestión de Sesión
    U->>GW: 7. Petición con Bearer Token
    GW->>GW: 8. Valida Token JWT, Scopes y Permisos
    GW-->>U: 9. Entrega respuesta del servicio target
```

---

## 3. Diagrama de Flujo de Proceso de Negocio

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso de Usuario al Portal"] --> B["Paso 1: Ingesta de Username y Contraseña"]
    B --> C{"¿Usuario Existe y Está ACTIVO?"}
    
    C -- "NO (Inactivo / Inexistente)" --> D["Notificar: Cuenta no autorizada o inactiva"]
    D --> END1["🔴 Fin: Acceso Invalido"]
    
    C -- "SÍ" --> E{"¿Cuenta Bloqueada por Intentos Fallidos?"}
    E -- "SÍ (>= 5 Intentos)" --> F["Notificar: Cuenta bloqueada por seguridad"]
    F --> END1
    
    E -- "NO" --> G{"¿Contraseña Correcta?"}
    G -- "NO" --> H["Incrementar Contador de Intentos Fallidos"]
    H --> I{"¿Intentos >= 5?"}
    I -- "SÍ" --> J["Cambiar Estado de Cuenta a BLOQUEADO"]
    J --> F
    I -- "NO" --> K["Notificar: Credenciales incorrectas"]
    K --> END1
    
    G -- "SÍ" --> L["Resetear Contador de Intentos Fallidos"]
    L --> M{"¿Requiere Cambio Obligatorio de Clave?"}
    M -- "SÍ" --> N["Solicitar Nueva Contraseña Cumpliendo Políticas"]
    N --> O["Actualizar Contraseña y Marcar como Regularizada"]
    O --> P["Cargar Perfiles y Capacidades Asignadas"]
    M -- "NO" --> P
    
    P --> Q{"¿Posee Múltiples Perfiles Activos?"}
    Q -- "SÍ" --> R["Presentar Selector de Perfil y Jefatura Territorial"]
    R --> S["Usuario Selecciona Contexto Operativo"]
    S --> T["Generar Token OAuth2/JWT con Scopes Específicos"]
    Q -- "NO" --> U["Asignar Perfil Único Activo por Defecto"]
    U --> T
    
    T --> V["Registrar Traza de Inicio de Sesión Exitosa"]
    V --> W["🔴 Fin: Sesión Iniciada"]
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

Este flujo de proceso es la referencia obligatoria para los entregables del módulo de seguridad e identidad:
- 📄 **`HU-USR-001`**: Autenticación de Usuarios, Emisión de Tokens JWT y Selección de Contexto Operativo.
- 📄 **`HU-USR-002`**: Administración de Usuarios, Perfiles RBAC, Jefaturas y Asignación de Roles de Firma Digital.
