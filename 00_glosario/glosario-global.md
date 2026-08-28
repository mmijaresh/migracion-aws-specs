# Glosario Global del Sistema y Catálogo de Reglas/Mensajes

> Este documento es la **Fuente Única de Verdad (Single Source of Truth)** para el levantamiento y generación de Historias de Usuario en el proyecto de migración a AWS.
> Todo término, regla o mensaje referenciado en los requerimientos debe estar catalogado aquí.

---

## 1. Nomenclatura, Siglas y Abreviaturas

| Sigla / Término | Nombre Completo | Descripción / Contexto |
| :--- | :--- | :--- |
| **AWS** | Amazon Web Services | Nube destino de la nueva arquitectura |
| **BSS** | Business Support System | Sistema de soporte al negocio, clientes y facturación |
| **MS-CON** | Microservicio de Conexión | Servicio gRPC/Kafka para integración con componentes externos |
| **MS-BSS** | Microservicio de Negocio BSS | Servicio en Quarkus/Camel para lógica de negocio BSS |
| **HU / US** | Historia de Usuario / User Story | Unidad funcional de entrega de software |
| **RN** | Regla de Negocio | Condición funcional obligatoria que rige el sistema |
| **MSG** | Mensaje del Sistema | Textos estandarizados de éxito, error o confirmación |
| **Sitio** | Estación Base / Nodo | Ubicación física o lógica de infraestructura |

---

## 2. Catálogo Global de Reglas de Negocio (RN)

> **Formato de Código:** `RN-[MODULO]-[CORRELATIVO]` (Ej: `RN-SIT-001`, `RN-CLI-010`, `RN-FAC-005`)

### Módulo: Sitios e Infraestructura (SIT)

#### `RN-SIT-001`: Estados permitidos para Baja de Sitio
- **Descripción:** Solo los sitios cuyo estado actual sea `ACTIVO` o `SUSPENDIDO` pueden ser dados de baja. Sitios en estado `INACTIVO`, `DADO_DE_BAJA` o `EN_MIGRACION` no deben permitir la acción.
- **Tipo / Severidad:** Bloqueante funcional.

#### `RN-SIT-002`: Validación de Servicios/Contratos Activos
- **Descripción:** No se permite la baja definitiva de un sitio si posee servicios, enlaces o contratos comerciales activos asociados. Requiere desvinculación previa o confirmación de supervisor.
- **Tipo / Severidad:** Bloqueante / Validación de dependencia.

#### `RN-SIT-003`: Justificación Obligatoria de Baja
- **Descripción:** Al solicitar la baja de un sitio, el campo "Motivo de Baja" es estrictamente obligatorio y debe tener una longitud mínima de 20 caracteres y máxima de 500 caracteres.
- **Tipo / Severidad:** Validación de formulario.

---

## 3. Catálogo Global de Mensajes del Sistema (MSG)

> **Formato de Código:**
> - Éxito: `MSG-SUC-[CORRELATIVO]`
> - Error / Validación: `MSG-ERR-[CORRELATIVO]`
> - Confirmación / Modal: `MSG-CNF-[CORRELATIVO]`
> - Advertencia: `MSG-WAR-[CORRELATIVO]`

### 3.1 Mensajes de Éxito (`MSG-SUC`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-SUC-001`** | `Operación completada exitosamente.` | Mensaje genérico de éxito |
| **`MSG-SUC-010`** | `El sitio {sitio_id} - {nombre_sitio} ha sido dado de baja correctamente.` | Confirmación de baja procesada |
| **`MSG-SUC-020`** | `Los cambios han sido guardados con éxito.` | Guardado general |

### 3.2 Mensajes de Error y Validación (`MSG-ERR`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-ERR-001`** | `Error interno del servidor. Por favor intente nuevamente más tarde.` | Error no controlado (500) |
| **`MSG-ERR-010`** | `El sitio seleccionado no se encuentra en un estado válido para realizar la baja.` | Violación de RN-SIT-001 |
| **`MSG-ERR-011`** | `No es posible dar de baja el sitio {sitio_id} porque mantiene {cantidad} servicios activos.` | Violación de RN-SIT-002 |
| **`MSG-ERR-012`** | `El motivo de baja es obligatorio y debe contener al menos 20 caracteres.` | Violación de RN-SIT-003 |
| **`MSG-ERR-040`** | `No tiene permisos suficientes para ejecutar esta acción.` | Control de accesos / Roles |

### 3.3 Mensajes de Confirmación (`MSG-CNF`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-CNF-001`** | `¿Está seguro de que desea aplicar los cambios?` | Confirmación genérica |
| **`MSG-CNF-010`** | `¿Está seguro de que desea dar de baja el sitio {nombre_sitio}? Esta acción suspenderá su operación.` | Modal previo a ejecutar baja |

---

## 4. Catálogo Técnico y de Arquitectura Común

| Componente / Servicio | Protocolo / Método | Endpoint / Tópico Base | Descripción |
| :--- | :--- | :--- | :--- |
| **API Gateway Sitios** | REST / JSON | `/api/v1/sitios` | Gestión CRUD y transiciones de sitios |
| **Servicio de Baja Sitio** | REST / POST | `/api/v1/sitios/{id}/baja` | Ejecuta la lógica y orquestación de baja |
| **Kafka EventBridge** | Kafka / Eventos | `telecom.sitios.eventos.v1` | Evento emitido tras la baja exitosa |
