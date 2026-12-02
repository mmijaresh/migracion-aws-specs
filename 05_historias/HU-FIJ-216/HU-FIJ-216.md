---
id: "HU-FIJ-216"
title: "Consulta de Materiales por Solicitud de Vale de Reserva (Modal de Detalle)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-215"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-026"
  - "RN-FIJ-027"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Standalone Components / Signals / Tailwind CSS)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / Spring Data JPA Records)"
  database: "Amazon Aurora PostgreSQL 16 (Serverless v2)"
last_updated: "2026-12-02"
---

# HU-FIJ-216 — Consulta de Materiales por Solicitud de Vale de Reserva (Modal de Detalle)

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-216` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD` |
| **Ruta del Flujo** | [gestion_vr-bandeja_atencion_solicitud.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md) |
| **Historias Precedentes** | `HU-FIJ-215` (Consulta y Filtrado en Bandeja de Atención VR) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Alta |

### Narrativa de la Historia de Usuario
**COMO** Analista de Operaciones de Red Fija, Gestor de Obra o Ingeniero Residente de Contrata (EECC),  
**QUIERO** abrir un modal de consulta técnica detallada desde el ícono de lupa en la grilla principal de atención de solicitudes VR, visualizando el desglose exhaustivo de partidas de materiales, sus códigos SAP normalizados, volúmenes formulados vs. finales, tipo de movimiento y estados de validación individual,  
**PARA** auditar de forma granular e inmutable los materiales solicitados o devueltos, verificar los sustentos técnicos en partidas observadas o rechazadas, y tomar decisiones operativas fundadas sin riesgo de alteración accidental de los datos.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Apertura no bloqueante del modal emergente modalizado titulado `"CONSULTA"` al pulsar el botón de lupa en la fila correspondiente de la bandeja principal.
  - Subtítulo contextual dinámico que expone el código del Itemplan asociado (ej. `"Itemplan: 26-9425212545"`).
  - Tabla interna de 9 columnas normalizadas: `PTR`, `CÓDIGO`, `CÓDIGO MATERIAL`, `MATERIAL`, `CANTIDAD SOLICITUD`, `CANTIDAD FINAL`, `TIPO SOLICITUD`, `DESCRIPCIÓN` y `VALIDADO`.
  - Exposición obligatoria del sustento técnico del analista validador en la columna `DESCRIPCIÓN` para partidas en estado `RECHAZADO` (`RN-FIJ-027`).
  - Representación del veredicto individual de cada material (`VALIDADO`, `PENDIENTE`, `RECHAZADO`) conforme a `RN-FIJ-026`.
  - Cierre limpio del modal mediante el botón `"Cerrar"`, el botón de aspa `"×"` o la tecla `ESC`.
  - Modo 100% solo lectura (Read-Only), sin inputs de edición ni acciones transaccionales destructivas.
  - Segregación de tenencia multi-empresa (`RN-GLO-002`): las contratas EECC solo pueden auditar solicitudes correspondientes a su empresa colaboradora.
- **Fuera del Alcance:**
  - Modificación o guardado de cantidades desde esta ventana (la edición funcional se realiza en los flujos de gestión operativa dedicados).
  - Emisión o descarga de Vales de Reserva en formato PDF/Excel (cubierto en historias complementarias).
  - Procesamiento transaccional de estados en SAP MM / SIROPE.

### Flujo Operativo Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario en Bandeja Atención VR"]) --> ClickLupa["Clic en ícono de lupa (Columna ACCIÓN)"]
    ClickLupa --> CallService["GET /api/v1/fija/gestion-vr/atencion-solicitudes/{id}/materiales"]
    CallService --> ValidateTenant{"¿Tenant EECC Autorizado? (RN-GLO-002)"}
    
    ValidateTenant -- No --> Forbidden["🔴 HTTP 403 Forbidden: MSG-FIJ-602<br/>Alerta de acceso denegado"]
    ValidateTenant -- Sí --> RenderModal["Desplegar Modal 'CONSULTA'<br/>Subtítulo: Itemplan: {itemplan}"]
    
    RenderModal --> RenderTable["Renderizar 9 Columnas de Materiales"]
    RenderTable --> CheckStatus{"¿Material Rechazado? (RN-FIJ-027)"}
    
    CheckStatus -- Sí --> ShowJustification["Exponer sustento técnico obligatorio en DESCRIPCIÓN"]
    CheckStatus -- No --> ShowInfo["Exponer notas informativas o campo vacío"]
    
    ShowJustification --> UserReviews["Usuario audita partidas y cantidades"]
    ShowInfo --> UserReviews
    
    UserReviews --> CloseAction["Clic en botón 'Cerrar' o presiona tecla ESC"]
    CloseAction --> EndModal(["🔴 Modal Cerrado / Retorno a Bandeja Principal"])
```

---

## Sección 2: Criterios de Aceptación y Escenarios BDD (Gherkin)

### Escenario 1: Apertura exitosa del modal de consulta con despliegue de 9 columnas
- **Dado que** un Analista de Operaciones autenticado con scope `fija:materiales:read` se encuentra en la bandeja principal de Atención de Solicitudes VR,
- **Cuando** hace clic en el ícono de lupa de la solicitud `201936016` asociada al Itemplan `26-9425212545`,
- **Entonces** se despliega el modal interactivo con el título `"CONSULTA"` y subtítulo `"Itemplan: 26-9425212545"`,
- **Y** la grilla presenta exactamente las 9 columnas: `PTR`, `CÓDIGO`, `CÓDIGO MATERIAL`, `MATERIAL`, `CANTIDAD SOLICITUD`, `CANTIDAD FINAL`, `TIPO SOLICITUD`, `DESCRIPCIÓN` y `VALIDADO`,
- **Y** para la partida de fibra óptica muestra: PTR `2026-1951300004`, Código Material `10402530107`, Material `cable f.opt.monomodo kp 32 fibras`, Cantidad Solicitud `450`, Cantidad Final `1200`, Tipo Solicitud `ADICIONAR` y Validado `VALIDADO`.

### Escenario 2: Auditoría de justificación obligatoria en materiales rechazados (RN-FIJ-027)
- **Dado que** el modal de consulta se encuentra abierto para una solicitud que contiene partidas con veredicto individual `RECHAZADO`,
- **Cuando** el usuario visualiza la fila correspondiente a dicho material,
- **Entonces** la columna `DESCRIPCIÓN` contiene obligatoriamente el sustento técnico ingresado por el validador,
- **Y** el badge de la columna `VALIDADO` se visualiza con estilo semántico de rechazo (color rojo/rose).

### Escenario 3: Segregación estricta de tenencia multi-empresa para contratistas EECC (RN-GLO-002)
- **Dado que** un Ingeniero Residente de la Contrata EECC `102` inicia sesión en el sistema,
- **Cuando** intenta acceder por manipulación de URL o interceptación a los materiales de una solicitud perteneciente a la EECC `105`,
- **Entonces** el backend responde con un error HTTP `403 Forbidden` (`MSG-FIJ-602`),
- **Y** el sistema notifica que el usuario no cuenta con autorización para auditar solicitudes de otra empresa colaboradora.

### Escenario 4: Cierre seguro del modal de consulta sin alteración de datos
- **Dado que** el modal de consulta de materiales está desplegado en pantalla,
- **Cuando** el usuario presiona el botón `"Cerrar"`, el aspa `"×"` superior o la tecla física `ESC`,
- **Entonces** el modal se cierra fluidamente liberando el foco,
- **Y** la bandeja principal subyacente conserva íntegramente sus filtros, ordenamiento y paginación activos.

---

## Sección 3: Arquitectura Técnica y Contratos Cloud Target

### 3.1. Arquitectura de Implementación
- **Microservicio Target:** `fija-gestion-vr-service` desplegado en AWS ECS Fargate bajo Spring Boot 3.3.x (Java 21 LTS).
- **Endpoint Principal:** `GET /api/v1/fija/gestion-vr/atencion-solicitudes/{codigo_solicitud}/materiales`.
- **Persistencia:** Amazon Aurora PostgreSQL 16 (Serverless v2) con proyecciones directas en Java 21 `record` para cero sobrecarga de memoria.
- **Frontend SPA:** Angular 18+ Standalone Components, Signal-based reactivity y Tailwind CSS.

### 3.2. Modelo de Datos Relacional (`solicitud_vale_reserva_detalle`)
La tabla almacena las partidas individuales de cada solicitud VR:

| Columna | Tipo de Dato | Nulo | Descripción |
| :--- | :--- | :--- | :--- |
| `id_solicitud_detalle` | `BIGSERIAL` | No | Identificador secuencial primario. |
| `codigo_solicitud` | `VARCHAR(20)` | No | Clave foránea a la cabecera `solicitud_vale_reserva`. |
| `ptr` | `VARCHAR(25)` | No | Código de la orden PTR asociada. |
| `itemplan` | `VARCHAR(20)` | No | Código del Itemplan vinculado. |
| `codigo_material` | `VARCHAR(20)` | No | Código oficial de inventario SAP (11 dígitos). |
| `descripcion_material` | `VARCHAR(255)` | No | Denominación técnica normalizada del material. |
| `cantidad_solicitud` | `NUMERIC(12, 2)` | No | Volumen formulado inicialmente. |
| `cantidad_final` | `NUMERIC(12, 2)` | No | Volumen resultante tras la evaluación técnica. |
| `tipo_solicitud` | `VARCHAR(20)` | No | Tipo movimiento (`ADICIONAR`, `DEVOLUCION`, `MODIFICAR`). |
| `descripcion_sustento` | `TEXT` | Sí | Sustento técnico (obligatorio si es `RECHAZADO`, `RN-FIJ-027`). |
| `estado_validacion` | `VARCHAR(20)` | No | Veredicto individual (`VALIDADO`, `PENDIENTE`, `RECHAZADO`, `RN-FIJ-026`). |

---

## Sección 4: Reglas de Negocio Oficiales y Mensajería

### 4.1. Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad y Auditoría de Estados | Toda consulta y visualización de partidas queda registrada en la bitácora de auditoría sin permitir mutación en operaciones de solo lectura. |
| `RN-GLO-002` | Segregación de Funciones y Tenencia Multi-Empresa | Las empresas contratistas (EECC) solo pueden consultar materiales de solicitudes que pertenezcan a su propia empresa colaboradora. |
| `RN-FIJ-026` | Veredictos Individuales de Materiales | Cada material cuenta con su propio estado de evaluación técnica (`VALIDADO`, `PENDIENTE`, `RECHAZADO`), permitiendo aprobación o desestimación parcial de la solicitud. |
| `RN-FIJ-027` | Sustento Técnico Obligatorio en Rechazo de Material | Si un material es evaluado como `RECHAZADO`, es mandatorio registrar y exponer el sustento técnico que fundamente la negativa en la columna `DESCRIPCIÓN`. |

### 4.2. Catálogo Oficial de Mensajes

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Disparo |
| :--- | :--- | :--- | :--- |
| `MSG-FIJ-601` | Error | Formato de código de solicitud de Vale de Reserva inválido. | Validación de parámetros en API Gateway / Controller. |
| `MSG-FIJ-602` | Error | Acceso no autorizado: No cuenta con permisos para auditar solicitudes de otra empresa colaboradora. | Violación de política multi-tenant (`RN-GLO-002`). |
| `MSG-FIJ-626` | Error | La solicitud de Vale de Reserva solicitada no existe en el sistema. | Solicitud no encontrada en base de datos (HTTP 404). |
| `MSG-GLO-001` | Error | Ocurrió un error inesperado al procesar la solicitud. Intente nuevamente más tarde. | Falla de infraestructura no controlada (HTTP 500). |

---

## Sección 5: Matriz de Trazabilidad y Enlaces Relativos

### 5.1. Evidencias Visuales de Referencia (Assets Locales)
- [Boton Grilla principal.png](assets/Boton%20Grilla%20principal.png) — Ubicación del ícono de lupa en la columna de acción de la bandeja principal.
- [Consulta.png](assets/Consulta.png) — Captura del modal de consulta oficial con título, subtítulo Itemplan, botón cerrar y las 9 columnas de auditoría de materiales.

### 5.2. Documentación Relativa Vinculada
- Especificación Funcional: [HU-FIJ-216-funcional.md](HU-FIJ-216-funcional.md) | Visor: [HU-FIJ-216-funcional.html](HU-FIJ-216-funcional.html)
- Especificación Técnica: [HU-FIJ-216-tecnica.md](HU-FIJ-216-tecnica.md) | Visor: [HU-FIJ-216-tecnica.html](HU-FIJ-216-tecnica.html)
- Flujo de Negocio: [gestion_vr-bandeja_atencion_solicitud.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md)
- Historia Precedente: [HU-FIJ-215.md](../HU-FIJ-215/HU-FIJ-215.md)
