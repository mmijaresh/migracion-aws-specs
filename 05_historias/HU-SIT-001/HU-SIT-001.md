---
id: HU-SIT-001
title: Consulta y Listado de Códigos Únicos en Grilla Principal
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
  - empresas
prerequisites: []
applicable_business_rules:
  - RN-GLO-002
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-007
  - RN-SIT-008
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21)
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
---

# HU-SIT-001 -- Consulta y Listado de Códigos Únicos en Grilla Principal

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Operaciones / Gestor de Implementación / Usuario autorizado (`ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANESTRATEGICA_CONTROLADOR` o rol operativo con permiso `Visualizar Codigo Unico` -- `RN-SIT-001`)
* **Quiero:** Consultar, filtrar dinámicamente y listar los sitios del inventario de infraestructura móvil mediante criterios operativos, geográficos y administrativos, visualizando sus estados de operatividad y navegando de forma paginada
* **Para:** Conocer la situación física y técnica de las estaciones de telecomunicaciones, verificar su operatividad y disponer de la información consolidada requerida para la planificación de obras e intervenciones, con datos estrictamente segregados por empresa

## 2. Reglas de Negocio (RN)
* `RN-GLO-002` [Autenticación y Sesión Activa]: Toda invocación a los servicios de consulta exige token JWT válido y perfil activo con permisos en Sites Inventory.
* `RN-SIT-001` [Permiso Base de Consulta]: El acceso a la grilla y la ejecución de consultas requiere el permiso explícito `Visualizar Codigo Unico`. Si el usuario carece del permiso, la ruta se bloquea o retorna HTTP 403 (`MSG-SIT-ERR-009`).
* `RN-SIT-002` [Situación y Coexistencia de Estados del Sitio]: Cada sitio cuenta de forma obligatoria con dos atributos independientes de condición: `Estado Global` (`ACTIVO` / `INACTIVO`) y `Operatividad Global` (`OPERATIVO` / `INOPERATIVO`). Son dimensiones ortogonales: un sitio puede ser `ACTIVO` e `INOPERATIVO` por fallas técnicas o mantenimiento, o `INACTIVO` e `INOPERATIVO` por desmontaje.
* `RN-SIT-005` [Segregación de Datos por Empresa]: Los gestores internos de Telefónica/Integratel con perfil global visualizan la totalidad de sitios registrados en el inventario. Los usuarios pertenecientes a Empresas Colaboradoras (EECC / Contratistas) únicamente visualizan y consultan los sitios donde su empresa figura como propietaria de infraestructura o contratista asignada.
* `RN-SIT-006` [Identificación Unívoca de Códigos y Nomenclatura]: Todo código único devuelto en la grilla corresponde a una estación irrepetible a nivel nacional bajo el formato corporativo estándar (ej: `PI00900`, `AR00864`).
* `RN-SIT-007` [Filtrado Dinámico Combinatorio y Modo Compacto/Expandido]: La grilla admite dos vistas de filtros gobernadas por el botón `: MÁS`: vista compacta (Códigos Únicos multiselección y Nombre de Estación) y vista expandida (Tipo de Estación, Estado Global, Operatividad, Renta, Fechas de Tráfico, Fechas P.E.S., Disolución Contractual y Propietario de Servicio).
* `RN-SIT-008` [Tratamiento de Fechas Hito y Búsqueda de Nulos]: El catálogo admite sitios sin tráfico registrado o sin fecha de Puesta en Servicio (P.E.S.). Las casillas de verificación "Fecha Tráfico (Nulos)" y "Fecha P.E.S (Nulos)" permiten filtrar explícitamente registros sin fecha registrada, deshabilitando automáticamente los respectivos selectores de calendario.

## 3. Criterios de Aceptación (Gherkin BDD)

### Escenario 1: Carga inicial de la grilla de Códigos Únicos en vista compacta
* **Dado que** un usuario con rol `ROLE_DESPLIEGUE_MOVIL_GESTOR` y permiso `Visualizar Codigo Unico` ingresa al módulo `/uniquecodes/`
* **Cuando** la vista principal finaliza su carga inicial
* **Entonces** la grilla presenta los primeros 10 registros ordenados por código único ascendente
* **Y** se despliega el resumen de paginación indicando el total de sitios disponibles (ej: *17,898 registros / 1,790 páginas*)
* **Y** la cabecera expone la barra de filtros en modo compacto con los campos "Códigos únicos", "Nombre estación" y el botón `: MÁS`.

### Escenario 2: Filtrado avanzado mediante panel expandido y banderas de nulos
* **Dado que** el gestor hace clic en el botón `: MÁS` desplegando el panel completo de filtros
* **Cuando** selecciona Tipo de Estación = "EBC", Estado Sitio = "Activo", Operatividad = "Operativo" y marca la casilla "Fecha Tráfico (Nulos)"
* **Y** presiona el botón azul `FILTRAR`
* **Entonces** el selector de calendario de fecha de tráfico se deshabilita visualmente
* **Y** la grilla refresca los datos desde la página 1 presentando exclusivamente las estaciones EBC activas y operativas que carecen de fecha de tráfico registrada (`RN-SIT-007`, `RN-SIT-008`).

### Escenario 3: Segregación institucional de inventario para contratista externa
* **Dado que** un usuario con rol de contratista perteneciente a la empresa colaboradora "COBRA PERU S.A." inicia sesión
* **Cuando** consulta la grilla de códigos únicos en `/uniquecodes/`
* **Entonces** el backend intercepta el token JWT e inyecta la restricción `id_empresa = 14` (`RN-SIT-005`)
* **Y** la grilla retorna únicamente los sitios asignados o de titularidad de dicha contratista, sin exponer el universo general de la operadora.

### Escenario 4: Búsqueda sin coincidencias en inventario
* **Dado que** el usuario ingresa un código inexistente en el filtro (ej: `ZZ99999`) y pulsa `FILTRAR`
* **Cuando** el backend ejecuta la consulta
* **Entonces** la tabla muestra la fila de estado vacío con el mensaje oficial `MSG-INF-SIT-001`: *"No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados."*
* **Y** los controles de paginación reflejan 0 registros y 0 páginas.

## 4. Especificación Técnica

### 4.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANESTRATEGICA_CONTROLADOR`, `ROLE_ADMIN`, `ROLE_EECC`
* **OAuth2 Scope:** `sites-inventory:sitios:leer`

### 4.2 Contratos de Integración (REST OpenAPI 3.0)

#### Endpoint: Consulta Paginada y Filtrada de Códigos Únicos
* **Ruta:** `POST /api/v1/sites-inventory/sitios/busqueda`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Request Body (`BusquedaSitiosRequestDTO.java`):**
```json
{
  "filtros": {
    "codigosUnicos": ["PI00900", "AR00864"],
    "nombreEstacion": "LA_TORRE",
    "tipoEstacion": "EBC",
    "estadoGlobal": "ACTIVO",
    "operatividadGlobal": "OPERATIVO",
    "renta": "Con renta[infra]",
    "fechaTraficoNula": true,
    "fechaTrafico": null,
    "fechaPesNula": false,
    "fechaPes": null,
    "disolucionContractual": "Plazo forzoso",
    "propietarioServicio": "TDP"
  },
  "paginacion": {
    "pagina": 0,
    "tamanio": 10,
    "ordenarPor": "codigoUnico",
    "direccion": "ASC"
  }
}
```
* **Response 200 OK (`PageResponseDTO<SitioGrillaDTO>.java`):**
```json
{
  "contenido": [
    {
      "codigoUnico": "PI00900",
      "tipoEstacion": "EBC",
      "nombreEstacion": "LA_TORRE_REEM",
      "estadoGlobal": "ACTIVO",
      "operatividadGlobal": "OPERATIVO",
      "estadoReqAlta": "finalizado-implementacion",
      "propietarioInfra": "TELEFONICA DEL PERU S.A.A."
    }
  ],
  "totalElementos": 17898,
  "totalPaginas": 1790,
  "paginaActual": 0,
  "tamanioPagina": 10
}
```

### 4.3 Esquema Relacional de Base de Datos (DDL PostgreSQL Aurora)
```sql
CREATE SCHEMA IF NOT EXISTS site;

CREATE TABLE IF NOT EXISTS site.sitio (
    id_sitio BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(20) NOT NULL UNIQUE,
    nombre_estacion VARCHAR(150) NOT NULL,
    tipo_estacion VARCHAR(30) NOT NULL,
    estado_global VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    operatividad_global VARCHAR(20) NOT NULL DEFAULT 'OPERATIVO',
    estado_requerimiento_alta VARCHAR(50),
    renta_infra VARCHAR(30),
    renta_piso VARCHAR(30),
    fecha_trafico DATE,
    fecha_pes DATE,
    disolucion_contractual VARCHAR(50),
    propietario_servicio VARCHAR(80),
    propietario_infra VARCHAR(100),
    id_empresa BIGINT NOT NULL,
    activo BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_sitio_cod_nombre ON site.sitio (codigo_unico, nombre_estacion);
CREATE INDEX IF NOT EXISTS idx_sitio_filtros ON site.sitio (tipo_estacion, estado_global, operatividad_global, id_empresa);
CREATE INDEX IF NOT EXISTS idx_sitio_fechas_nulas ON site.sitio (fecha_trafico, fecha_pes) WHERE fecha_trafico IS NULL OR fecha_pes IS NULL;
```

## 5. Evidencias Visuales y Trazabilidad

### 5.1 Capturas de Interfaz As-Is
* **Pantalla con Filtros Expandidos (`: MÁS`):** [`assets/consulta_codigos_unicos_expandido.png`](assets/consulta_codigos_unicos_expandido.png)
* **Pantalla con Filtros Colapsados (Modo Compacto):** [`assets/consulta_codigos_unicos_colapsado.png`](assets/consulta_codigos_unicos_colapsado.png)
* **Menú de Acciones por Sitio (`⋮`):** [`assets/consulta_codigos_unicos_acciones_por_sitio.png`](assets/consulta_codigos_unicos_acciones_por_sitio.png)

### 5.2 Trazabilidad de Requerimiento
* **Módulo:** Sites Inventory / Códigos Únicos (`/uniquecodes/`)
* **Historias Relacionadas:** [HU-SIT-002](file:///c:/Users/AGuerrero/OneDrive%20-%20GlobalR%20Peru%20SAC/Escritorio/Framework%20Hub%20Lean/migracion-aws-specs/05_historias/HU-SIT-002/HU-SIT-002.md), [HU-SIT-003](file:///c:/Users/AGuerrero/OneDrive%20-%20GlobalR%20Peru%20SAC/Escritorio/Framework%20Hub%20Lean/migracion-aws-specs/05_historias/HU-SIT-003/HU-SIT-003.md), [HU-SIT-012](file:///c:/Users/AGuerrero/OneDrive%20-%20GlobalR%20Peru%20SAC/Escritorio/Framework%20Hub%20Lean/migracion-aws-specs/05_historias/HU-SIT-012/HU-SIT-012.md)
