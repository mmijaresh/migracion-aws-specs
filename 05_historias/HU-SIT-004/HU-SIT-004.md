---
id: HU-SIT-004
title: Edición y Actualización de Atributos de Código Único
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-003
applicable_business_rules:
  - RN-SIT-006
  - RN-SIT-013
  - RN-SIT-014
  - RN-SIT-015
  - RN-SIT-016
  - RN-SIT-017
  - RN-SIT-018
  - RN-SIT-020
  - RN-SIT-024
  - RN-SIT-025
  - RN-SIT-026
  - RN-SIT-027
  - RN-SIT-028
  - RN-SIT-029
  - RN-SIT-030
  - RN-SIT-031
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora
  event_broker: Apache Kafka (MSK)
---

# HU-SIT-004 -- Edición y Actualización de Atributos de Código Único

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Infraestructura / Administrador (`ROLE_ADMIN`, `ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANNING`, `ROLE_GESTOR_DESMONTAJE`) con permisos de actualización
* **Quiero:** Modificar la información técnica, física, de ubicación, situación operativa y componentes de un sitio existente en el inventario mediante un formulario interactivo con permisos granulares por sección y campo
* **Para:** Mantener sincronizada la ficha técnica del sitio ante adendas contractuales, replanteos de ingeniería en campo o ceses de operación (bajas), garantizando la integridad de datos y un registro inmutable de auditoría para sustentar revisiones regulatorias

## 2. Reglas de Negocio (RN)
* `RN-SIT-006` [Estructura Modular de Tres Pestañas]: El formulario de edición preserva las pestañas `Resumen`, `Torre` y `Propietario`.
* `RN-SIT-018` [Validación Transversal al Guardar]: Al presionar `ACTUALIZAR`, se validan todas las pestañas de forma síncrona, bloqueando si hay inconsistencias (`MSG-SIT-ERR-005`).
* `RN-SIT-027` [Inmutabilidad Condicional de Nombre de Estación]: El nombre del sitio solo es editable si no registra obras en ejecución activas en el Plan de Obras; si tiene obras activas, el campo permanece bloqueado en modo solo lectura (`MSG-SIT-ERR-006`).
* `RN-SIT-028` [Permisos Granulares por Sección y Rol]: Se aplican directivas de edición por rol (Planning modifica cobertura/tráfico; Desmontaje habilita switches de baja; Administrador edita todos los campos).
* `RN-SIT-029` [Control de Transición de Situación Operativa]: La modificación de los switches `Estado Global` y `Operatividad Global` exige justificación técnica si el sitio pasa a inoperativo o inactivo.
* `RN-SIT-030` [Bitácora Detallada de Auditoría de Cambios - LogDetails]: Todo cambio genera un registro atómico en la tabla histórica con valor anterior, valor nuevo, usuario, IP y timestamp UTC.
* `RN-SIT-031` [Toast y Notificación Post-Actualización]: Emisión obligatoria del mensaje Toast `MSG-SIT-SUC-001` ("El código unico se ha actualizado correctamente.") tras la persistencia.

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_ADMIN`, `ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANNING`, `ROLE_GESTOR_DESMONTAJE`
* **OAuth2 / JWT Scope:** `sites-inventory:sitio:editar`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint 1: Actualizar Atributos de Sitio
* **Ruta:** `PUT /api/v1/sites-inventory/sitios/{idSitio}`
* **Request Body:**
```json
{
  "nombreEstacion": "CIUDAD_BLANCA_1",
  "medioTx": "FIBRA OPTICA",
  "tipoAdquisicion": "Propio",
  "propietarioServicio": "INTEGRATEL PERU S.A.A.",
  "estadoGlobal": "ACTIVO",
  "operatividadGlobal": "OPERATIVO",
  "torre": {
    "alturaTorre": 42.0,
    "tipoMimetizado": "PALMERA"
  },
  "propietario": {
    "titularTerreno": "PRIVADO",
    "titularTorre": "INTEGRATEL"
  },
  "justificacionCambio": "Ampliación de altura de torre por adenda técnica de ingeniería."
}
```
* **Response 200 OK:**
```json
{
  "codigo": "MSG-SIT-SUC-001",
  "mensaje": "El código unico se ha actualizado correctamente.",
  "idSitio": 10452,
  "nombreEstacion": "CIUDAD_BLANCA_1",
  "fechaActualizacion": "2026-09-30T16:45:00Z"
}
```

#### Endpoint 2: Consultar Bitácora Histórica de Cambios
* **Ruta:** `GET /api/v1/sites-inventory/sitios/{idSitio}/auditoria`
* **Response 200 OK:**
```json
[
  {
    "idLog": 9012,
    "campoModificado": "torre.alturaTorre",
    "valorAnterior": "36.0",
    "valorNuevo": "42.0",
    "usuario": "gestor.sitios",
    "fechaCambio": "2026-09-30T16:45:00Z",
    "justificacion": "Ampliación de altura de torre por adenda técnica de ingeniería."
  }
]
```

### 3.3 Modelo Relacional Impactado (PostgreSQL Aurora)
* `sites_inventory.sitio_codigo_unico`: Actualización de atributos maestros.
* `sites_inventory.sitio_torre`: Actualización de altura y mimetizado.
* `sites_inventory.sitio_propietario`: Actualización de titularidades.
* `sites_inventory.auditoria_sitio_log`: Inserción de deltas de cambios por campo.

### 3.4 Eventos Kafka (Apache Kafka MSK)
* **Topic:** `hublean.sites-inventory.sitio-actualizado.v1`
* **Payload:**
```json
{
  "eventId": "c3d4e5f6-7a8b-9c0d-1e2f-3a4b5c6d7e8f",
  "eventType": "SITIO_ACTUALIZADO",
  "timestamp": "2026-09-30T16:45:00Z",
  "payload": {
    "idSitio": 10452,
    "nombreEstacion": "CIUDAD_BLANCA_1",
    "camposModificados": ["torre.alturaTorre"],
    "usuario": "gestor.sitios"
  }
}
```

## 4. Criterios de Aceptación (BDD Gherkin)

```gherkin
# language: es
@dominio_sites_inventory @gestion_codigos_unicos
Característica: Edición y Actualización de Atributos de Código Único

  @smoke @happy_path
  Escenario: Actualización exitosa de atributos físicos con registro de auditoría
    Dado que el usuario autorizado abre el formulario de edición del sitio "CIUDAD_BLANCA_1"
    Cuando modifica la altura de la torre a 42.0 metros
    Y proporciona la justificación de cambio
    Y presiona "ACTUALIZAR"
    Entonces el sistema persiste las modificaciones en base de datos
    Y registra el valor anterior "36.0" y el nuevo "42.0" en la bitácora de auditoría
    Y emite la notificación Toast "MSG-SIT-SUC-001"

  @negative @nombre_inmutable_con_obras
  Escenario: Bloqueo de cambio de nombre cuando el sitio registra obras activas
    Dado que el sitio "CIUDAD_BLANCA_1" registra un Itemplan en estado "EN OBRA"
    Cuando el usuario intenta modificar el nombre de la estación
    Entonces el campo se encuentra deshabilitado en solo lectura
    Y el sistema bloquea cualquier intento de alteración con "MSG-SIT-ERR-006"
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Trazabilidad Inmutable:** Cada modificación genera registros de solo inserción (Append-Only) en la bitácora `auditoria_sitio_log`.
* **Concurrencia Optimista:** Control de versiones mediante columna `@Version` para evitar sobreescritura accidental entre gestores.

### 5.2 Definition of Ready (DoR)
* [x] Insumo funcional revisado en `04_borradores/HU-SIT-004/HU-SIT-004-input.md`.
* [x] Reglas `RN-SIT-027` a `RN-SIT-031` catalogadas.

### 5.3 Definition of Done (DoD)
* [ ] Pruebas unitarias de permisos granulares y auditoría con cobertura $\ge 85\%$.
* [ ] Verificación de eventos Kafka emitidos ante actualizaciones.
