---
id: HU-SIT-010
title: Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-027
  - RN-SIT-038
  - RN-SIT-063
  - RN-SIT-064
  - RN-SIT-065
  - RN-SIT-066
  - RN-SIT-067
  - RN-SIT-068
  - RN-SIT-069
  - RN-SIT-070
  - RN-SIT-071
  - RN-SIT-083
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
---

# HU-SIT-010 -- Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Despliegue Móvil / Gestor de Homologación de Accesos (`ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_ADMIN`) con permiso `Editar codigos unicos similares`
* **Quiero:** Vincular uno o varios códigos únicos similares a un código único durante la edición individual y definir cuál de ellos actúa como el código principal que rige sobre el grupo
* **Para:** Eliminar discrepancias operativas, evitar duplicidades de inventario y asegurar que solo el código principal concentre el estado activo y el tráfico operativo, dejando a los homónimos o secundarios en estado inactivo e inoperativo de forma controlada

## 2. Reglas de Negocio (RN)
* `RN-SIT-063` [Exclusión de Autorreferencia]: Un código único no puede ser seleccionado como similar de sí mismo (`MSG-SIT-ERR-024`).
* `RN-SIT-064` [Pertenencia Exclusiva a un Único Grupo]: Un código único solo puede pertenecer a un clúster de similares a la vez. No se permiten asignaciones a múltiples grupos simultáneos (`MSG-SIT-ERR-025`).
* `RN-SIT-065` [Unicidad del Nodo Rector Principal]: Solo puede existir un único código principal por grupo a la vez. Marcar un nuevo principal degrada automáticamente al anterior a secundario.
* `RN-SIT-066` [Cascada de Inactividad e Inoperatividad en Secundarios]: Al designar un código principal, todos los códigos secundarios del clúster actualizan de forma automática e inmediata su estado a `INACTIVO` y su operatividad a `INOPERATIVO` (`MSG-SIT-CNF-003`).
* `RN-SIT-067` [Reactivación por Excepción]: Los códigos secundarios pueden ser reactivados posteriormente de manera individual por contingencia técnica sin perder su vinculación al grupo.
* `RN-SIT-068` [Sincronización Bidireccional de Cluster]: Toda vinculación o desvinculación se refleja bidireccionalmente en las fichas de todos los miembros del grupo.
* `RN-SIT-069` [Badges Visuales en Grilla]: El código principal se resalta con badge azul sólido, mientras que los secundarios se muestran con badge outline.
* `RN-SIT-070` [Permiso Granular RBAC]: Requiere el permiso específico `Editar codigos unicos similares`.
* `RN-SIT-083` [Desvinculación Explícita de Cluster]: Si el usuario apaga el toggle "Codigo único similar", el sistema abre modal de confirmación `MSG-SIT-CNF-005` y, al guardar, desvincula el código del grupo.

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_ADMIN`, `ROLE_DESPLIEGUE_MOVIL_GESTOR`
* **OAuth2 Scope:** `sites-inventory:sitio:similares`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint 1: Vincular o Actualizar Clúster de Similares
* **Ruta:** `PUT /api/v1/sites-inventory/sitios/{idSitio}/similares`
* **Request Body:**
```json
{
  "esSimilar": true,
  "esPrincipal": true,
  "codigosSimilaresIds": [10453, 10454]
}
```
* **Response 200 OK:**
```json
{
  "codigo": "MSG-SIT-SUC-001",
  "mensaje": "El código unico se ha actualizado correctamente.",
  "idGrupo": "grp-sim-99012",
  "idPrincipal": 10452,
  "secundariosActualizados": [10453, 10454]
}
```

#### Endpoint 2: Desvincular Código del Clúster
* **Ruta:** `DELETE /api/v1/sites-inventory/sitios/{idSitio}/similares`
* **Response 200 OK:**
```json
{
  "codigo": "MSG-SIT-SUC-001",
  "mensaje": "El código unico se ha desvinculado correctamente del grupo de similares.",
  "idSitio": 10453
}
```

### 3.3 Eventos Kafka MSK
* **Topic:** `hublean.sites-inventory.cluster-similares-actualizado.v1`
* **Key:** `idGrupo`

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Vinculación con designación de principal y cascada de inactividad
* **Dado que** el gestor edita el código `LI07395`, activa el switch "Codigo único similar" y lo marca como "Principal"
* **Y selecciona** como similares los códigos `LI07395A` y `LI07395B`
* **Cuando** confirma la acción en el diálogo `MSG-SIT-CNF-003` y guarda los cambios
* **Entonces** el sistema persiste la agrupación bidireccional, asigna a `LI07395` como principal y conmuta automáticamente `LI07395A` y `LI07395B` a `INACTIVO` e `INOPERATIVO`.

### Escenario 2: Desvinculación de un código secundario del grupo
* **Dado que** el gestor edita el código secundario `LI07395B` y desactiva el switch "Codigo único similar"
* **Cuando** confirma el diálogo modal `MSG-SIT-CNF-005` y hace clic en "GUARDAR"
* **Entonces** `LI07395B` queda desvinculado del cluster y ya no aparece en el listado de similares de `LI07395`.

## 5. Evidencias y Diagramas

```mermaid
flowchart TD
    Inicio(["🟢 Abrir modal de edición"]) --> ToggleSim{"¿Activa toggle 'Similar'?"}
    ToggleSim -- No (Desactivar) --> ModalDesv["Modal MSG-SIT-CNF-005: Desvincular del grupo"]
    ModalDesv --> GuardarDesv["Guardar: Remover del cluster"]

    ToggleSim -- Sí --> TogglePrinc{"¿Activa toggle 'Principal'?"}
    TogglePrinc -- Sí --> SelSimilares["Seleccionar códigos similares (excluye autorreferencia)"]
    SelSimilares --> ModalConf["Modal MSG-SIT-CNF-003: Alerta cascada inactivo/inoperativo"]
    ModalConf --> PersistirPrinc["Guardar: Principal ACTIVO / Secundarios INACTIVOS"]

    TogglePrinc -- No --> VistaSoloLectura["Permanecer como miembro secundario sin jerarquía rectora"]
```

### Evidencias de Pantalla (Assets)
- Listado Casos Similares 1: ![Similares 1](assets/listado_codigos_unicos_casos_similares_1.png)
- Listado Casos Similares 2: ![Similares 2](assets/listado_codigos_unicos_casos_similares_2.png)
- Modal Edición Toggle Principal: ![Similares 3](assets/listado_codigos_unicos_casos_similares_3.png)
- Toast Actualizado Correctamente: ![Toast](assets/toast_actualizado_correctamente_codigo_unico.png)
