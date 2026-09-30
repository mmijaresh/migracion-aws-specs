---
id: HU-SIT-002
title: Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-GLO-002
  - RN-SIT-005
  - RN-SIT-009
  - RN-SIT-010
  - RN-SIT-011
status: Ready_for_Development
priority: Medium
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21)
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
---

# HU-SIT-002 -- Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Operaciones / Gestor de Implementación / Usuario del sistema (`ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANESTRATEGICA_CONTROLADOR` o rol con capacidad `Visualizar Codigo Unico` -- `RN-SIT-009`)
* **Quiero:** Acceder a la información detallada de un sitio específico a partir de la grilla de Códigos Únicos mediante la opción "Ver Detalle", navegando de forma reactiva entre sus cuatro pestañas: Información Básica, Torre, Propietario / Infraestructura y Actividades
* **Para:** Auditar, verificar y consultar los atributos maestros de localización, características estructurales del soporte, condiciones contractuales y suministros energéticos en modo de solo lectura estricto, garantizando la integridad de los datos antes de emitir órdenes de trabajo o aprobaciones de mantenimiento

## 2. Reglas de Negocio (RN)
* `RN-GLO-002` [Autenticación y Sesión Activa]: Toda consulta a la ficha técnica requiere token JWT válido y perfil operativo activo.
* `RN-SIT-005` [Segregación de Visibilidad por Empresa]: Los usuarios pertenecientes a Empresas Colaboradoras (EECC / Contratistas) solo pueden consultar el detalle de sitios donde su empresa figure como propietaria de infraestructura o contratista asignada. Si un usuario intenta consultar directamente un sitio no autorizado mediante manipulación de URL (`/uniquecodes/{codigo_no_autorizado}`), el backend deniega el acceso con código HTTP 403 (`MSG-SIT-ERR-009`).
* `RN-SIT-009` [Modo Consulta y Solo Lectura Estricto]: La ficha técnica en esta historia opera estrictamente en modalidad de solo lectura. Ningún campo, selector o indicador admite modificación ni guardado desde esta pantalla.
* `RN-SIT-010` [Integridad y Disponibilidad de Pestañas Técnicas]: Todo código único válido cargado en la ficha técnica expone la información sincronizada en sus 4 pestañas (`Información Básica`, `Torre`, `Propietario` y `Actividades`). Si el sitio carece de datos en una sección secundaria (ej: sin subarrendamiento o sin servidumbre), se presentan guiones o etiquetas indicativas `"No Aplica"` o `"-"` sin producir excepciones nulas.
* `RN-SIT-011` [Protección de Sección Documental en Pestaña Actividades]: En la pestaña 'Actividades', el sub-bloque 'Registro de actividades' opera como visor de historial (mostrando `"Sin datos registrados."` -- `MSG-SIT-INF-003` en ausencia de registros), mientras que el sub-bloque 'Documentos' evalúa el permiso específico `Ver Documentos`. Si el usuario carece de dicho permiso, el contenedor se bloquea y renderiza el aviso de restricción: *"Usted no tiene permisos para ver esta sección"*.

## 3. Criterios de Aceptación (Gherkin BDD)

### Escenario 1: Acceso a la Ficha Técnica y navegación por pestañas
* **Dado que** un usuario con permiso `Visualizar Codigo Unico` hace clic en la opción "Ver Detalle" del menú `⋮` del sitio `TU00112`
* **Cuando** la aplicación carga la ruta `/uniquecodes/TU00112`
* **Entonces** se activa por defecto la pestaña "Información Básica" mostrando los badges semánticos `ACTIVO` y `OPERATIVO`, datos toponímicos (`OCONA_REEM`), coordenadas decimales y el enlace a Google Maps
* **Y** al alternar hacia la pestaña "Torre", se visualizan los datos estructurales (Ubicación: `OUTDOOR`, Tipo: `Autosoportada`, Altura: `30.00 m`) en modo solo lectura
* **Y** al alternar a "Propietario", se exponen los 6 sub-bloques de contratos, cánones de renta y suministro eléctrico sin controles de edición activos (`RN-SIT-009`, `RN-SIT-010`).

### Escenario 2: Restricción de acceso documental en pestaña Actividades
* **Dado que** un usuario consulta la pestaña "Actividades" de un sitio pero su perfil carece del permiso `Ver Documentos`
* **Cuando** visualiza los contenedores de dicha pestaña
* **Entonces** el contenedor 'Registro de actividades' despliega el texto informativo `MSG-SIT-INF-003`: *"Sin datos registrados."*
* **Y** el contenedor 'Documentos' oculta el repositorio y renderiza el aviso restrictivo: *"Usted no tiene permisos para ver esta sección"* (`RN-SIT-011`).

### Escenario 3: Intento de consulta de sitio ajeno por usuario de empresa colaboradora
* **Dado que** un usuario de la contrata "COBRA PERU" intenta acceder por URL directa a `/uniquecodes/TU00999`, cuyo propietario es otra entidad externa
* **Cuando** el microservicio backend intercepta la solicitud GET
* **Entonces** se aplica la validación de pertenencia empresarial (`RN-SIT-005`)
* **Y** rechaza la petición con código HTTP `403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-009`: *"No cuenta con los permisos requeridos para ejecutar esta acción."*.

## 4. Especificación Técnica

### 4.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANESTRATEGICA_CONTROLADOR`, `ROLE_ADMIN`, `ROLE_EECC`
* **OAuth2 Scopes:** `sites-inventory:sitios:detalle:leer`, `sites-inventory:documentos:leer` (opcional para tab Documentos)

### 4.2 Contrato de Integración REST OpenAPI 3.0

#### Endpoint: Consulta Completa de Ficha Técnica de Sitio
* **Ruta:** `GET /api/v1/sites-inventory/sitios/{codigoUnico}/detalle`
* **Headers:** `Authorization: Bearer <JWT>`
* **Response 200 OK (`SitioDetalleCompletoDTO.java`):**
```json
{
  "codigoUnico": "TU00112",
  "informacionBasica": {
    "estadoGlobal": "ACTIVO",
    "operatividadGlobal": "OPERATIVO",
    "traficoMovil": true,
    "reubicacion": false,
    "codigoUnicoAnterior": null,
    "nombreEstacion": "OCONA_REEM",
    "tipoEstacion": "EBC",
    "fechaBaja": null,
    "tipoServicio": "Móvil",
    "propietarioServicio": "TDP",
    "codigoMtc": "MTC-00112",
    "medioTx": "Microondas",
    "vendorEquipo": "HUAWEI",
    "estadoReqAlta": "Finalizado Implementacion",
    "ultimaFechaTrafico": "2021-04-20",
    "primeraFechaPes": "2021-04-15",
    "subtipoEbc": "Estación Base Celular",
    "fechaTrunco": null,
    "direccion": "CALLE PRINCIPAL S/N - PREDIO EL CARMEN",
    "latitud": -16.425120,
    "longitud": -73.104580,
    "departamento": "AREQUIPA",
    "provincia": "CAMANA",
    "distrito": "OCONA",
    "centroPoblado": "OCONA",
    "codigoUbigeo": "040201",
    "tipoZona": "URBANA",
    "msnm": 15,
    "alrededorPenitenciario": false,
    "googleMapsUrl": "https://maps.google.com/?q=-16.425120,-73.104580"
  },
  "torre": {
    "ubicacionTorre": "OUTDOOR",
    "clasificacionTorre": "ROOFTOP",
    "tipoTorre": "Autosoportada",
    "alturaTorre": 30.00,
    "alturaEdificio": 0.00,
    "tipoMimetizado": "No Aplica",
    "mimetizado": "No"
  },
  "propietario": {
    "terminosContractuales": {
      "instalacionViaPublica": false,
      "instalacionEquiposPorTorrero": true,
      "tipoGerencia": "B2B"
    },
    "infraestructura": {
      "indicativoRenta": "Con renta",
      "razonSocial": "TELEFONICA DEL PERU S.A.A.",
      "tipoAdquisicion": "Torrero",
      "tipoPlazo": "Plazo forzoso",
      "plazoContrato": "10 años",
      "limiteDias": 30,
      "fechaInicio": "2020-01-01",
      "fechaFin": "2029-12-31"
    },
    "piso": {
      "indicativoRenta": "Con renta",
      "razonSocial": "TORRES UNIDAS DEL PERU S.R.L.",
      "tipoAdquisicion": "Tercero",
      "tipoPlazo": "Plazo forzoso",
      "plazoContrato": "5 años",
      "limiteDias": 30,
      "fechaInicio": "2020-02-15",
      "fechaFin": "2025-02-14"
    },
    "servidumbrePaso": {
      "tipoAdquisicion": "Tercero",
      "tipoPlazo": "Plazo no forzoso",
      "fechaInicio": "2020-03-01",
      "fechaFin": null
    },
    "suministroElectrico": {
      "tipoAdquisicion": "Propio",
      "razonSocial": "TELEFONICA DEL PERU S.A.A.",
      "empresaDistribuidora": "SOCIEDAD ELÉCTRICA DEL SUR OESTE S.A.",
      "numSuministro": "SUM-8834912",
      "tarifa": "BT5B",
      "localSubestacion": "SUB-ESTACIÓN OCOÑA",
      "potenciaContratada": "15.00 kW"
    },
    "espacioAdicional": {
      "indicativoRenta": "Con renta",
      "tipoMoneda": "PEN",
      "monto": 1500.00,
      "fechaInicio": "2020-06-01",
      "fechaFin": "2025-05-31",
      "tipoPlazo": "Plazo forzoso"
    }
  },
  "actividades": {
    "totalActividades": 0,
    "mensajeActividades": "Sin datos registrados.",
    "tienePermisoDocumentos": false
  }
}
```

### 4.3 Esquema Relacional de Base de Datos (DDL PostgreSQL Aurora)
```sql
-- Tablas asociadas a la Ficha Técnica de Sitio
CREATE TABLE IF NOT EXISTS site.sitio_torre (
    id_torre BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(20) NOT NULL REFERENCES site.sitio(codigo_unico) ON DELETE CASCADE,
    ubicacion_torre VARCHAR(50),
    clasificacion_torre VARCHAR(50),
    tipo_torre VARCHAR(50),
    altura_torre NUMERIC(6,2),
    altura_edificio NUMERIC(6,2),
    tipo_mimetizado VARCHAR(50),
    mimetizado VARCHAR(10),
    fecha_modificacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS site.sitio_propietario_contrato (
    id_contrato BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(20) NOT NULL REFERENCES site.sitio(codigo_unico) ON DELETE CASCADE,
    instalacion_via_publica BOOLEAN DEFAULT FALSE,
    instalacion_equipos_torrero BOOLEAN DEFAULT FALSE,
    tipo_gerencia VARCHAR(50),
    -- Infraestructura
    indicativo_renta_infra VARCHAR(30),
    tipo_adquisicion_infra VARCHAR(50),
    propietario_infra_prop VARCHAR(100),
    tipo_plazo_infra VARCHAR(50),
    plazo_contrato_infra INT,
    tipo_moneda_infra VARCHAR(10),
    monto_infra NUMERIC(12,2),
    fecha_inicio_infra DATE,
    fecha_fin_infra DATE,
    limite_dias_infra INT,
    -- Piso
    tipo_instalacion VARCHAR(50),
    indicativo_renta_piso VARCHAR(30),
    tipo_adquisicion_piso VARCHAR(50),
    propietario_piso_prop VARCHAR(100),
    tipo_plazo_piso VARCHAR(50),
    plazo_contrato_piso INT,
    tipo_moneda_piso VARCHAR(10),
    monto_piso NUMERIC(12,2),
    fecha_inicio_piso DATE,
    fecha_fin_piso DATE,
    limite_dias_piso INT,
    -- Servidumbre de paso
    tipo_adquisicion_servpaso VARCHAR(50),
    propietario_servpaso VARCHAR(100),
    -- Suministro Eléctrico
    tipo_adquisicion_sumelec VARCHAR(50),
    propietario_sumelec VARCHAR(100),
    empresa_sumelec VARCHAR(100),
    tarifa_sumelec VARCHAR(30),
    num_suministro_sumelec VARCHAR(50),
    local_se_sumelec VARCHAR(100),
    potencia_contratada_sumelec NUMERIC(8,2),
    -- Espacio Adicional
    indicativo_renta_ea VARCHAR(30),
    tipo_moneda_ea VARCHAR(10),
    monto_ea NUMERIC(12,2),
    fecha_inicio_ea DATE,
    fecha_fin_ea DATE,
    tipo_plazo_ea VARCHAR(50),
    fecha_modificacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_sitio_torre_cod ON site.sitio_torre (codigo_unico);
CREATE UNIQUE INDEX IF NOT EXISTS idx_sitio_prop_cod ON site.sitio_propietario_contrato (codigo_unico);
```

## 5. Evidencias Visuales y Trazabilidad

### 5.1 Capturas de Interfaz As-Is
* **Tab 1: Información Básica:** [`assets/consulta_detalle_sitio_tab1_informacion_basica.png`](assets/consulta_detalle_sitio_tab1_informacion_basica.png)
* **Tab 2: Torre:** [`assets/consulta_detalle_sitio_tab2_torre.png`](assets/consulta_detalle_sitio_tab2_torre.png)
* **Tab 3: Propietario (Infraestructura / Piso / Suministros):** [`assets/consulta_detalle_sitio_tab3_propietario.png`](assets/consulta_detalle_sitio_tab3_propietario.png)
* **Tab 4: Actividades y Control Documental:** [`assets/consulta_detalle_sitio_tab4_actividades.png`](assets/consulta_detalle_sitio_tab4_actividades.png)

### 5.2 Trazabilidad de Requerimiento
* **Módulo:** Sites Inventory / Códigos Únicos / Detalle (`/uniquecodes/{codigo_unico}`)
* **Historias Relacionadas:** [HU-SIT-001](file:///c:/Users/AGuerrero/OneDrive%20-%20GlobalR%20Peru%20SAC/Escritorio/Framework%20Hub%20Lean/migracion-aws-specs/05_historias/HU-SIT-001/HU-SIT-001.md), [HU-SIT-004](file:///c:/Users/AGuerrero/OneDrive%20-%20GlobalR%20Peru%20SAC/Escritorio/Framework%20Hub%20Lean/migracion-aws-specs/05_historias/HU-SIT-004/HU-SIT-004.md)
