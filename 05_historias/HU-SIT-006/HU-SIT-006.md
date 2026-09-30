---
id: HU-SIT-006
title: Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-037
  - RN-SIT-038
  - RN-SIT-039
  - RN-SIT-040
  - RN-SIT-041
  - RN-SIT-042
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
---

# HU-SIT-006 -- Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Operaciones / Gestor de Despliegue Móvil / Reubicador / Administrador de Soporte (`ROLE_OPERACIONES`, `ROLE_REUBICADOR`, `ROLE_DESPLIEGUE`, `ROLE_ADMIN`) con asignación múltiple de roles
* **Quiero:** Actualizar en bloque la situación operativa, fechas clave de ciclo de vida (baja, tráfico, master plan), correlación histórica de reubicaciones y nombres de estación de múltiples códigos únicos mediante la carga de archivos estructurados (Excel `.xlsx` o `.csv`), aplicando validaciones cruzadas de consistencia semántica
* **Para:** Garantizar la consistencia operativa y regulatoria del parque de sitios a nivel nacional, sincronizar estados reales de cese o reactivación de tráfico, aplicar reglas de infraestructura móvil sin recurrir a ediciones manuales propensas a error, y salvaguardar la integridad de la bitácora de auditoría histórica

## 2. Reglas de Negocio (RN)
* `RN-SIT-037` [Consistencia Estado vs Operatividad]: Si un sitio se marca como `INACTIVO`, su operatividad debe ser forzosamente `INOPERATIVO` y requiere fecha de baja obligatoria. Un sitio inactivo no puede cursar tráfico (`MSG-SIT-ERR-019`).
* `RN-SIT-038` [Cascada de Fecha de Baja y Reversión]: Asignar fecha de baja cambia automáticamente el estado a `INACTIVO` y la operatividad a `INOPERATIVO`. El blanqueo (reversión de baja) solo está permitido sobre el nodo principal de un clúster de códigos similares (`MSG-SIT-ERR-020`).
* `RN-SIT-039` [Desduplicación Heurística de Fecha de Tráfico]: Si el archivo incluye múltiples registros para un mismo Código Único con fechas de tráfico distintas, el sistema desduplica el lote en memoria preservando la fecha más reciente (`RN-SIT-039`).
* `RN-SIT-040` [Validación Anti-Colisión y Anti-Autorreferencia de Reubicaciones]: En "Código anterior y reubicado", un código no puede ser anterior de sí mismo, ni puede registrarse un código reubicado que ya figure como activo en otra estación (`MSG-SIT-ERR-024`, `MSG-SIT-ERR-025`).
* `RN-SIT-041` [Identificación Dual en Fecha Master Plan]: Se admite identificación mediante Código Único o Código de Seguimiento de Búsqueda y Saneamiento (`BYS`), validando formato de fecha válido y proyección a futuro (`MSG-SIT-ERR-028`).
* `RN-SIT-042` [Unicidad Global de Nombre de Estación]: La actualización masiva de nombres de estación valida unicidad nacional en inventario, bloqueando nombres duplicados o que tengan obras activas (`MSG-SIT-ERR-030`).

## 3. Especificación Técnica

### 3.1 Roles, Scopes y Asignación Múltiple
* **Roles Autorizados:** `ROLE_OPERACIONES`, `ROLE_REUBICADOR`, `ROLE_DESPLIEGUE`, `ROLE_ADMIN`
* **OAuth2 Scopes:**
  - `sites-inventory:masivo:estado`
  - `sites-inventory:masivo:baja`
  - `sites-inventory:masivo:trafico`
  - `sites-inventory:masivo:reubicacion`
  - `sites-inventory:masivo:masterplan`
  - `sites-inventory:masivo:nombre`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint: Validación Semántica Especializada (Paso 2)
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/validar-semantica`
* **Request Body:**
```json
{
  "casuistica": "ESTADO_OPERATIVIDAD",
  "filas": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estadoGlobal": "INACTIVO",
      "operatividadGlobal": "OPERATIVO",
      "fechaBaja": null
    }
  ]
}
```
* **Response 200 OK:**
```json
{
  "idSesionCarga": "a91b2c34-88f1-419b-a719-f9c109283741",
  "total": 1,
  "conformes": 0,
  "errores": 1,
  "detalles": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estado": "ERROR",
      "observacion": "Inconsistencia: Un sitio con estado INACTIVO debe registrar operatividad INOPERATIVO y fecha de baja obligatoria."
    }
  ]
}
```

### 3.3 Eventos Kafka MSK
* **Topic:** `hublean.sites-inventory.sitio-ciclo-vida-actualizado.v1`
* **Key:** `codigoUnico`

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Rechazo de sitio inactivo con operatividad operativa
* **Dado que** el Gestor de Operaciones carga una plantilla de "Estado y operatividad global"
* **Cuando** una fila contiene `LI07395` con estado `INACTIVO` y operatividad `OPERATIVO`
* **Entonces** el validador rechaza la fila con estado `ERROR` y mensaje `MSG-SIT-ERR-019`
* **Y** no se persiste hasta que se corrija la inconsistencia en el archivo.

### Escenario 2: Reversión de baja permitida solo en nodo principal
* **Dado que** un usuario intenta blanquear la fecha de baja para reactivar un sitio
* **Cuando** el código pertenece a un nodo secundario de un clúster de similares
* **Entonces** la fila se marca con `ERROR` indicando `MSG-SIT-ERR-020` ("La reversión de baja solo se permite en el nodo principal").

## 5. Evidencias y Diagramas

```mermaid
flowchart TD
    Inicio(["🟢 Archivo cargado"]) --> Selector{"Casuística seleccionada"}
    Selector -- "Estado y Operatividad" --> ValEstado{"¿Inactivo y Operativo?"}
    ValEstado -- Sí --> ErrEstado["🔴 Error MSG-SIT-ERR-019"]
    ValEstado -- No --> OkEstado["🟢 Conforme"]

    Selector -- "Fecha de Baja" --> ValBaja{"¿Blanqueo en nodo secundario?"}
    ValBaja -- Sí --> ErrBaja["🔴 Error MSG-SIT-ERR-020"]
    ValBaja -- No --> OkBaja["🟢 Conforme (Cascada Inactivo/Inoperativo)"]

    Selector -- "Última Fecha Tráfico" --> Desdup["Desduplicación en memoria: preservar fecha más reciente"]
    Desdup --> OkTrafico["🟢 Conforme"]
```

### Evidencias de Pantalla (Assets)
- Asignación Múltiple de Roles: ![Roles](assets/asignacion_multiple_roles_usuario.png)
- Paso 1 Asistente: ![Paso 1](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)
- Paso 2 Validación: ![Paso 2](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)
- Paso 3 Resultados: ![Paso 3](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)
