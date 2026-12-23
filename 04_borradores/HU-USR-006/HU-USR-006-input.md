---
id: HU-USR-006
title: Login Federado Cognito/Entra ID, Alta JIT Idempotente y Consulta Interna de Autorización
epic: Gestión de Identidad y Seguridad Base (HL-134)
domain: usuarios
bounded_context: security
shared_dependencies:
  - cognito_entra_id
  - microservicios_dominio
prerequisites: []
applicable_business_rules:
  - RN-GLO-002
  - RN-USR-006
status: Draft
priority: Critical
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento: HU-USR-006

> **Estado del Documento:** Borrador Funcional Formalizado (MVP Etapa 0 — Security)  
> **Dominio:** `usuarios` / `security` (Shared Kernel Transversal)  
> **Fecha de Formalización:** 2026-12-11  
> **Flujo de Referencia:** [`autenticacion_y_gestion_usuarios.md`](../../02_contexto/flujos/usuarios/autenticacion_y_gestion_usuarios.md)

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-USR-006`
- **Título de la Historia:** Login Federado Cognito/Entra ID, Alta JIT Idempotente y Consulta Interna de Autorización
- **Sistema Origen / Target:** Nuevo módulo IAM Target (`ms-genesis-security` + `ng-gesosis-shell`, reemplaza autenticación local monolítica y `HU-USR-002`)
- **Módulo Funcional:** IAM / Autenticación y Autorización (AuthN / AuthZ)
- **Rol de Usuario (Como):** Usuario General (Integratel / EECC) y Microservicios de Dominio (`sites_inventory`, `pangea`, `ticketera`, `fija`, `masdespliegue`)
- **Acción / Necesidad (Quiero):** Autenticarme mediante el flujo federado de Amazon Cognito + Microsoft Entra ID para obtener un token JWT válido, registrarme automáticamente (Alta *Just-In-Time* idempotente) en mi primer ingreso sin permisos asignados, y permitir que los microservicios de dominio consulten mi perfil de autorización vigente (EECC, roles, scopes y estado).
- **Valor / Beneficio (Para):** Eliminar la gestión local de contraseñas, centralizar la identidad corporativa en Entra ID/Cognito y desbloquear la autorización granular RBAC y segregación de EECC en los 5 dominios de negocio.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la arquitectura Target GESOSIS, Integratel gestiona las altas y bajas corporativas en Microsoft Entra ID federado con Amazon Cognito. Cognito emite un token JWT ligero con el identificador externo configurable (por defecto `preferred_username`). La autorización granular (roles, scopes, 17 jefaturas territoriales y Empresa Colaboradora única) se gobierna en el dominio `security`.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa a la aplicación web (`ng-gesosis-shell`) y es redirigido al inicio de sesión OIDC/PKCE de Amazon Cognito / Entra ID.
- **Paso posterior en la operación (✅ Entregado):**  
  Con el token emitido, la aplicación consulta el perfil de sesión (`HU-USR-007`) y los microservicios de dominio validan las autorizaciones del usuario consumiendo el servicio interno de autorización con caché temporal de corto plazo (60 segundos).
- **Premisa de Estado Operativo:**  
  Todo usuario autenticado por Cognito cuyo registro no exista aún en el módulo de seguridad se aprovisiona automáticamente como `ACTIVO`, sin empresa colaboradora asignada y sin roles ni permisos (`roles = []`, `scopes = []`, `menu = []`). Si el usuario ya existe y su estado es `INACTIVO`, se deniega el acceso.

---

## 3. Comportamiento Funcional y Reglas de Operación

| Elemento / Capacidad | Tipo | ¿Obligatorio? | Comportamiento Esperado | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Autenticación OIDC/PKCE** | Flujo Federado | **Sí** | Delega el ingreso de credenciales a Cognito + Entra ID; nunca almacena ni valida contraseñas locales. | ✅ Definido |
| **Identificador Externo Configurable** | Parámetro de Configuración | **Sí** | Extrae el identificador del sujeto desde el claim configurado (por defecto `preferred_username`), permitiendo cambiarlo a `sub`, `email` u `oid` sin afectar el identificador interno ni las relaciones de negocio. | ✅ Definido |
| **Alta JIT Idempotente** | Proceso Automático | **Sí** | Ante el primer ingreso con token válido, crea el usuario en estado `ACTIVO`, sin empresa colaboradora asignada y sin roles ni permisos. Llamadas concurrentes o repetidas no duplican el registro. | ✅ Definido |
| **Consulta Interna de Autorización** | Servicio Inter-Dominio | **Sí** | Expone los permisos vigentes del usuario (`identificador interno`, `empresa colaboradora`, `estado`, `roles`, `scopes`, `jefaturas`) para ser consumidos por los microservicios de los 5 dominios. | ✅ Definido |
| **Trazabilidad de Peticiones** | Cabeceras de Correlación | **Sí** | Exige y devuelve las cabeceras de trazabilidad corporativa (`UNICA-ServiceId` y `UNICA-PID`), incluso ante respuestas de error. | ✅ Definido |

> 🚫 **Fuera de Alcance para esta HU:** Gestión de contraseñas locales (`HU-USR-002` obsoleta), creación manual de usuarios, asignación administrativa de EECC/roles (`HU-USR-003`/`HU-USR-004`/`HU-USR-005`) y renderizado visual del menú (`HU-USR-008`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo** | Toda operación transaccional exige token JWT válido y posesión activa del rol/scope autorizado. | ✅ Validado |
| **`RN-USR-006`** | **Pertenencia Única a Empresa Colaboradora (EECC)** | Al completarse la asignación administrativa posterior al alta JIT, el usuario solo puede pertenecer a una única EECC o a Integratel/TDP. En el alta JIT inicial la EECC inicia sin asignar. | ✅ Validado |

---

## 5. Mensajería Esperada

- **Acceso Denegado por Cuenta Inactiva:** *"Su cuenta se encuentra inactiva en GESOSIS. Contacte al Administrador de Seguridad."*
- **Token Inválido o Expirado:** *"Su sesión ha expirado o las credenciales no son válidas. Inicie sesión nuevamente."*
- **Usuario No Encontrado en Consulta Interna:** *"No se encontró información de autorización para el identificador consultado."*

---

## 6. Referencias y Evidencias

* **Glosario SSOT:** [`usuarios.md`](../../01_glosario/dominios/usuarios.md)
* **Flujo Oficial:** [`autenticacion_y_gestion_usuarios.md`](../../02_contexto/flujos/usuarios/autenticacion_y_gestion_usuarios.md)
