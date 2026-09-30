---
id: HU-SIT-003
title: Creación manual de Código Único de Sitio desde Formulario
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-006
  - RN-SIT-012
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
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora
  event_broker: Apache Kafka (MSK)
---

# HU-SIT-003 -- Creación manual de Código Único de Sitio desde Formulario

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Operaciones / Administrador de Sitios (`ROLE_ADMIN`, `ROLE_CREADOR_CU`) con permiso explícito `crear codigo unico`
* **Quiero:** Registrar manualmente un nuevo Código Único de Sitio a través de un formulario modal estructurado en tres pestañas (`Resumen`, `Torre` y `Propietario`), completando sus atributos técnicos, territoriales y de infraestructura
* **Para:** Incorporar de forma inmediata un nuevo nodo al inventario oficial de infraestructura de red sin depender de un flujo de Búsqueda y Saneamiento previo, garantizando la unicidad del nombre, la exactitud geográfica en coordenadas WGS84 para el territorio peruano y la consistencia en el catálogo de activos

## 2. Reglas de Negocio (RN)
* `RN-SIT-001` [Unicidad de Código Único de Sitio]: El nombre de la estación debe ser único a nivel nacional; si ya existe, se rechaza la persistencia con `MSG-SIT-ERR-001`.
* `RN-SIT-002` [Validación de Coordenadas Geográficas Perú]: Latitud en rango $[-18.5, -0.0]$ y Longitud en $[-81.5, -68.5]$ bajo datum WGS84 con al menos 4 decimales (`MSG-SIT-ERR-002`).
* `RN-SIT-006` [Estructura de Tres Pestañas en Ficha Técnica]: Navegación modular dividida en: 1) Resumen (general y ubicación), 2) Torre (física y estructura), 3) Propietario (titularidad y contrato).
* `RN-SIT-012` [Control de Acceso RBAC - Permiso Crear Código Único]: El botón "NUEVO" y el endpoint de alta se reservan a usuarios con el scope `sites-inventory:sitio:crear`.
* `RN-SIT-013` [Nomenclatura Estándar Corporativa]: Nombre en mayúsculas alfanuméricas sin espacios, utilizando guiones bajos como separador (ej: `LIMA_SAN_ISIDRO_1`).
* `RN-SIT-014` [Jerarquía Territorial y Consistencia Ubigeo]: Validación en cascada Departamento $\rightarrow$ Provincia $\rightarrow$ Distrito $\rightarrow$ Centro Poblado contra catálogo oficial INEI.
* `RN-SIT-015` [Integridad de Atributos Físicos de Torre]: Altura vertical $> 0.0$ metros, tipo de torre y mimetizado obligatorios (`MSG-SIT-ERR-003`).
* `RN-SIT-016` [Matriz de Propietario y Términos Contractuales]: Razón social de Propietario Servicio y Tipo de Adquisición obligatorios.
* `RN-SIT-017` [Desglose Obligatorio de Matriz de Propietario]: Especificación obligatoria de titularidad sobre Terreno, Torre, Energía, Contenedor y Mimetizado.
* `RN-SIT-018` [Validación Transversal al Guardar]: La acción GUARDAR valida de forma síncrona todas las pestañas, bloqueando la transacción y resaltando los campos en rojo ante omisiones (`MSG-SIT-ERR-005`).
* `RN-SIT-020` [Comportamiento Reactivo y Derivación de Estados]: Los estados globales de operatividad y habilitación de fechas se calculan reactivamente según el requerimiento de alta.
* `RN-SIT-024` [Requerimiento Condicional de Estación Móvil]: La sección de Estación Móvil aplica única y estrictamente si el tipo de estación es `EB`/`EBC` o `HBTS`.
* `RN-SIT-025` [Sugerencia Automática de Nomenclatura]: El botón "GENERAR NOMBRES" sugiere candidatos válidos basados en distrito y correlativo.
* `RN-SIT-026` [Notificación Toast Post-Creación]: Emisión obligatoria del Toast de confirmación `MSG-SIT-SUC-002` ("El código unico se ha creado correctamente") tras el guardado.

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_ADMIN`, `ROLE_CREADOR_CU`
* **OAuth2 / JWT Scope:** `sites-inventory:sitio:crear`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint 1: Crear Código Único de Sitio
* **Ruta:** `POST /api/v1/sites-inventory/sitios`
* **Request Payload:**
```json
{
  "nombreEstacion": "CIUDAD_BLANCA_1",
  "tipoEstacion": "EBC",
  "medioTx": "FIBRA OPTICA",
  "tipoAdquisicion": "Propio",
  "propietarioServicio": "INTEGRATEL PERU S.A.A.",
  "codigoMtc": "MTC-7712",
  "ubicacion": {
    "departamentoId": "04",
    "provinciaId": "0401",
    "distritoId": "040101",
    "centroPoblado": "AREQUIPA",
    "direccion": "AV. EJERCITO 1020",
    "latitud": -16.3988,
    "longitud": -71.5369
  },
  "estacionMovil": {
    "estadoRequerimientoAlta": "Inicio de implementación"
  },
  "torre": {
    "tipoTorre": "VENTISQUERO",
    "alturaTorre": 36.0,
    "tipoMimetizado": "PALMERA"
  },
  "propietario": {
    "titularTerreno": "PRIVADO",
    "titularTorre": "INTEGRATEL",
    "titularEnergia": "SEAL",
    "titularContenedor": "PROPIO",
    "titularMimetizado": "PROPIO"
  }
}
```
* **Response 201 Created:**
```json
{
  "codigo": "MSG-SIT-SUC-002",
  "mensaje": "El código unico se ha creado correctamente.",
  "idSitio": 10452,
  "nombreEstacion": "CIUDAD_BLANCA_1",
  "estadoGlobal": "ACTIVO",
  "operatividadGlobal": "OPERATIVO",
  "fechaCreacion": "2026-09-30T16:30:00Z"
}
```

### 3.3 Modelo Relacional Impactado (PostgreSQL Aurora)
* `sites_inventory.sitio_codigo_unico`: Registro principal con índice único sobre `nombre_estacion`.
* `sites_inventory.sitio_torre`: Atributos de estructura física y altura.
* `sites_inventory.sitio_propietario`: Matriz de titularidad y términos de adquisición.
* `sites_inventory.sitio_ubicacion`: Georreferenciación PostGIS (`geom GEOMETRY(Point, 4326)`).

### 3.4 Eventos Kafka (Apache Kafka MSK)
* **Topic:** `hublean.sites-inventory.sitio-creado.v1`
* **Clave de partición:** `nombreEstacion`
* **Payload:**
```json
{
  "eventId": "b1c2d3e4-5f6a-7b8c-9d0e-1f2a3b4c5d6e",
  "eventType": "SITIO_CREADO",
  "timestamp": "2026-09-30T16:30:00Z",
  "payload": {
    "idSitio": 10452,
    "nombreEstacion": "CIUDAD_BLANCA_1",
    "tipoEstacion": "EBC",
    "latitud": -16.3988,
    "longitud": -71.5369,
    "usuarioCreacion": "gestor.sitios"
  }
}
```

## 4. Criterios de Aceptación (BDD Gherkin)

```gherkin
# language: es
@dominio_sites_inventory @gestion_codigos_unicos
Característica: Creación manual de Código Único de Sitio desde Formulario

  @smoke @happy_path
  Escenario: Registro exitoso de Código Único completando las tres pestañas
    Dado que el usuario tiene permiso "crear codigo unico"
    Y pulsa el botón "NUEVO" abriendo el formulario modal
    Cuando completa los datos de Resumen con nombre "CIUDAD_BLANCA_1"
    Y completa los datos físicos de Torre con altura de 36.0 metros
    Y completa la matriz de titularidad en Propietario
    Y presiona "GUARDAR"
    Entonces el sistema persiste el nuevo sitio en la base de datos
    Y emite la notificación Toast "MSG-SIT-SUC-002"
    Y la grilla principal se actualiza insertando el nuevo registro en la primera fila

  @validation @coordenadas_invalidas
  Escenario: Bloqueo de registro por coordenadas fuera de los límites de Perú
    Dado que el usuario ingresa una latitud de -25.0000 o longitud de -90.0000
    Cuando presiona "GUARDAR"
    Entonces el sistema bloquea el guardado
    Y resalta el campo en rojo mostrando el error "MSG-SIT-ERR-002"

  @negative @nombre_duplicado
  Escenario: Bloqueo de persistencia por nombre de estación existente
    Dado que el nombre "LIMA_MIRAFLORES_1" ya está registrado en el inventario
    Cuando el usuario intenta guardar un nuevo sitio con dicho nombre
    Entonces el sistema rechaza la transacción con código 409 y mensaje "MSG-SIT-ERR-001"
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Soporte Geoespacial:** Uso de PostGIS para indexación espacial `GIST(geom)` y validación instantánea de colisiones de cobertura.
* **Tiempo de Respuesta:** Latencia máxima de 800 ms en la persistencia del registro y cierre del modal.

### 5.2 Definition of Ready (DoR)
* [x] Insumo funcional revisado en `04_borradores/HU-SIT-003/HU-SIT-003-input.md`.
* [x] Reglas `RN-SIT-001` a `RN-SIT-026` homologadas en el catálogo.

### 5.3 Definition of Done (DoD)
* [ ] Pruebas unitarias de validación geoespacial y unicidad con cobertura $\ge 85\%$.
* [ ] Verificación de eventos Kafka en topic de sitios creados.
