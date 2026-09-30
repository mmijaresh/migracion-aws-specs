---
id: HU-SIT-011
title: Edición Individual de Código Único para Asociación de Reubicación de Sitio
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
  - RN-SIT-072
  - RN-SIT-073
  - RN-SIT-074
  - RN-SIT-075
  - RN-SIT-076
  - RN-SIT-077
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
---

# HU-SIT-011 -- Edición Individual de Código Único para Asociación de Reubicación de Sitio

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Despliegue Móvil / Reubicador (`ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_REUBICADOR`, `ROLE_ADMIN`) con permisos `Editar Codigo Unico` y `Editar Codigo Unico Anterior`
* **Quiero:** Marcar un código único receptor como una reubicación y vincularle mediante búsqueda sensitiva el código único del sitio anterior que está siendo reemplazado
* **Para:** Garantizar la trazabilidad del traslado/sustitución de la infraestructura, asegurando que el código original pase automáticamente a estado Inactivo e Inoperativo, y que ambos sitios mantengan referencia cruzada en sus fichas técnicas sin duplicidad de inventario

## 2. Reglas de Negocio (RN)
* `RN-SIT-072` [Despliegue Dinámico y Obligatoriedad de Código Anterior]: Al activar el switch "Reubicación" (`ON`), el selector predictivo "Código único (Anterior)" se despliega y adquiere condición estrictamente obligatoria (`MSG-SIT-ERR-065`).
* `RN-SIT-073` [Exclusión de Autorreferencia Circular]: El selector predictivo excluye al propio código en edición para evitar que un sitio sea reubicación de sí mismo (`MSG-SIT-ERR-024`).
* `RN-SIT-074` [Exclusión de Códigos Previamente Reubicados]: No se permite seleccionar como anterior un código que ya figure como reemplazado en otra reubicación activa (`MSG-SIT-ERR-066`).
* `RN-SIT-075` [Transacción Atómica y Cascada de Apagado]: Al confirmar el diálogo `MSG-SIT-CNF-004`, el código anterior cambia de forma atómica a `INACTIVO` e `INOPERATIVO`, mientras que el receptor preserva `ACTIVO` y `OPERATIVO` (`MSG-SIT-ERR-067` ante fallo).
* `RN-SIT-076` [Aviso Fijo de Reubicación en Código Anterior]: La ficha técnica y el formulario de edición del sitio anterior renderizan el aviso de solo lectura: *"Codigo único reubicado en: [CODIGO_RECEPTOR]"* (`MSG-SIT-INF-007`).
* `RN-SIT-077` [Permisos Granulares RBAC]: La operación exige la conjunción de permisos `Editar Codigo Unico` y `Editar Codigo Unico Anterior`.

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_REUBICADOR`, `ROLE_ADMIN`
* **OAuth2 Scope:** `sites-inventory:sitio:reubicar`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint 1: Búsqueda Predictiva de Códigos Anteriores Elegibles
* **Ruta:** `GET /api/v1/sites-inventory/sitios/{idSitio}/candidatos-reubicacion?query={q}`
* **Response 200 OK:**
```json
[
  {
    "idSitio": 10451,
    "codigoUnico": "UC00253",
    "nombreEstacion": "SAN_BORJA_CENTRO",
    "estadoGlobal": "ACTIVO",
    "operatividadGlobal": "OPERATIVO"
  }
]
```

#### Endpoint 2: Formalizar Reubicación de Sitio
* **Ruta:** `POST /api/v1/sites-inventory/sitios/{idSitioReceptor}/reubicar`
* **Request Body:**
```json
{
  "idSitioAnterior": 10451,
  "codigoUnicoAnterior": "UC00253"
}
```
* **Response 200 OK:**
```json
{
  "codigo": "MSG-SIT-SUC-001",
  "mensaje": "El código unico se ha actualizado correctamente.",
  "idSitioReceptor": 10452,
  "codigoUnicoReceptor": "UC00254",
  "idSitioAnterior": 10451,
  "codigoUnicoAnterior": "UC00253",
  "estadoSitioAnterior": {
    "estadoGlobal": "INACTIVO",
    "operatividadGlobal": "INOPERATIVO",
    "aviso": "Codigo único reubicado en: UC00254"
  }
}
```

### 3.3 Eventos Kafka MSK
* **Topic:** `hublean.sites-inventory.sitio-reubicado.v1`
* **Key:** `codigoUnicoReceptor`

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Asociación exitosa de reubicación y apagado del sitio anterior
* **Dado que** el gestor edita el código activo `UC00254` y activa el toggle switch "Reubicación"
* **Y selecciona** como código anterior a `UC00253`
* **Cuando** confirma el diálogo modal `MSG-SIT-CNF-004` y pulsa "GUARDAR"
* **Entonces** el sistema persiste la relación atómicamente, `UC00254` permanece Activo/Operativo con referencia a `UC00253`, y `UC00253` pasa automáticamente a Inactivo e Inoperativo con aviso `"Codigo único reubicado en: UC00254"`.

### Escenario 2: Exclusión de código ya utilizado en reubicaciones previas
* **Dado que** el código `UC00100` ya fue reubicado en otra estación
* **Cuando** el usuario escribe `UC00100` en el buscador de códigos anteriores
* **Entonces** el sistema no lo retorna entre las opciones elegibles para prevenir duplicidades genealógicas.

## 5. Evidencias y Diagramas

```mermaid
flowchart TD
    Inicio(["🟢 Abrir modal edición de sitio receptor (UC00254)"]) --> ToggleReub{"¿Activa toggle 'Reubicación'?"}
    ToggleReub -- No --> EdicionNormal["Edición estándar de atributos"]
    ToggleReub -- Sí --> DespliegaSelector["Desplegar selector 'Código único (Anterior)' (Obligatorio)"]
    DespliegaSelector --> BuscaAnterior["Buscar sitio anterior (excluye receptor y ya reubicados)"]
    BuscaAnterior --> SeleccionaAnterior["Selecciona UC00253 y pulsa GUARDAR"]
    SeleccionaAnterior --> ModalConf["Modal MSG-SIT-CNF-004: Confirma inactividad e inoperatividad"]
    ModalConf --> Transaccion["Transacción Atómica en BD:<br>1. Receptor: código_anterior = 'UC00253'<br>2. Anterior: Inactivo, Inoperativo, aviso reubicado"]
    Transaccion --> Fin(["🔴 Grilla actualizada y Toast MSG-SIT-SUC-001"])
```

### Evidencias de Pantalla (Assets)
- Ficha de Código Reubicado: ![Reubicado 1](assets/codigo_unico_reubicado_1.png)
- Detalle de Reubicación: ![Reubicado 2](assets/codigo_unico_reubicado_2.png)
- Modal Edición con Toggle Reubicación: ![Reubicado 3](assets/codigo_unico_reubicado_3.png)
- Aviso de Sitio Reubicado: ![Reubicado 4](assets/codigo_unico_reubicado_4.png)
