# Módulo Transversal: Usuarios (Shared Kernel)

> **Propósito:** Definir identidades, roles, permisos RBAC y scopes OAuth2/JWT compartidos por todos los dominios.

## Roles y Matriz RBAC (Resumen)
| Role | Descripción | Alcance |
| :--- | :--- | :--- |
| `ROLE_ADMIN` | Administrador global con permisos de configuración | global |
| `ROLE_OPS` | Operaciones de campo y despliegue | dominios: pangeaco, mas_despliegue |
| `ROLE_FIJA_MANAGER` | Responsable de planes y órdenes del dominio Fija | dominio: fija |
| `ROLE_TICKET` | Soporte y gestión de tickets | dominio: ticketera |

## Scopes OAuth2 / JWT (Ejemplos)
* `usuarios:read`, `usuarios:write` — Gestión de identidad y perfiles.
* `dominio:recurso:accion` — Pattern general para recursos por dominio (ej: `fija:itemplan:create`).

## Notas de Integración
* Todos los servicios deben validar scopes en el token JWT antes de permitir acciones críticas.
* La matriz completa de roles y mapeos se debe mantener centralizada aquí y referenciar desde las historias técnicas.

