---
id: "HU-MAS-058"
title: "Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-COMBINATORIA"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexCombinatoria"
  permission_db_id: 319
  endpoint: "/getLineaOpexCombinatoria"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Grid Component)"
  backend: "Genesis / Spring Boot 3.3 (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x Multi-AZ"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 6.00
estimated_hours:
  dev: 8.00
  test: 2.00
  lead: 4.00
  total: 20.00
assigned_lead: "Carlos Alvarado"
assigned_developer: "Backend / Frontend Squad +Despliegue"
last_updated: "2026-11-19"
---

# Historia de Usuario HU-MAS-058: Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX

---

## 1. Resumen Ejecutivo y Metadatos

| Atributo | Detalle |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-058` |
| **Título** | Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX |
| **Épica Madre** | `HL-134` (Gestión Administrativa de Órdenes de Compra y Finanzas CAPEX/OPEX) |
| **Módulo Funcional** | Administrativo / Presupuesto y Finanzas OPEX / Combinatorias Contables |
| **Dominio / Bounded Context** | `mas_despliegue` (Subdominio: Presupuesto y Gestión Contable OPEX) |
| **Actores Principales** | Analista GETEC, Supervisor Financiero OPEX, Gestor Móvil Telefónica, Gestor Integratel |
| **Flujo de Negocio** | `FLUJO-MAS-ADM-PRE-COMBINATORIA` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md`) |
| **Microservicio Target** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Estimación y Complejidad** | Media / **6.00 Story Points** (20.00 horas ideales) |
| **Estado** | `Generated` |

### 1.1. Propósito de Negocio
En los proyectos de telecomunicaciones móviles, ciertas actividades contractuales y de mantenimiento preventivo/correctivo no constituyen activos fijos capitalizables (CAPEX), sino gastos corrientes operativos (**OPEX**). Toda obra de gasto corriente ejecutada en Más Despliegue (como servicios de mantenimiento de sitios SBE o soporte de campo) debe imputarse contablemente de forma obligatoria a una terna estructurada reconocida por SAP FI/CO, compuesta por el **Centro de Costos (CECO)**, la **Cuenta Contable** de gasto y el **Área Funcional**.

La presente historia de usuario implementa la consola maestra de consulta y auditoría que permite a los analistas financieros de GETEC y gestores operativos buscar, filtrar, visualizar y exportar el catálogo completo de combinatorias contables OPEX vigentes en el sistema, asegurando la consistencia previa requerida para la asignación de líneas presupuestarias y la emisión no bloqueante de órdenes de compra en SAP ERP.

---

## 2. Contexto de Negocio y Criterios de Éxito

### 2.1. Formato Estándar Ágil
```text
COMO:    Analista GETEC o Supervisor Financiero OPEX responsable del control presupuestal en Más Despliegue,
QUIERO:  Consultar, filtrar y visualizar en una grilla interactiva paginada el catálogo integral de combinatorias contables activas (CECO, Cuenta Contable y Área Funcional),
PARA:    Auditar que los subproyectos y contratos de gasto operativo dispongan de ternas contables homologadas ante SAP FI/CO, previniendo inconsistencias en la imputación y asegurando el gobierno financiero.
```

### 2.2. Criterios de Éxito
1. **Consulta Paginada y Ordenable:** Carga de registros en grilla de alta densidad con soporte de paginación configurable (10, 25, 50, 100) y ordenamiento por fecha de registro descendente por defecto.
2. **Filtros de Búsqueda Reactivos:** Búsqueda combinada e independiente por `CECO`, `Cuenta Contable` y `Área Funcional` con soporte de coincidencia parcial insensible a mayúsculas/minúsculas.
3. **Auditoría Inmutable (`RN-GLO-001`):** Despliegue transparente del usuario que registró la combinatoria (`usuario_registro`) y la marca temporal de creación (`fecha_registro`).
4. **Gobierno de Accesos (`RN-GLO-002`):** Protección del endpoint y la vista bajo el scope OAuth2 `mas_despliegue:presupuesto:combinatoria_opex:read`.
5. **Hub de Navegación Operativa:** Punto de enlace para el disparo de acciones de mantenimiento: alta unitaria interactiva (`HU-MAS-059`) e importación masiva vía Excel (`HU-MAS-060`).

---

## 3. Especificación Funcional Nuclear

### 3.1. Reglas de Negocio Aplicables

| Código | Nombre de Regla | Definición y Comportamiento Funcional |
| :--- | :--- | :--- |
| **RN-MAS-010** | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La combinatoria contable aplica de manera exclusiva a la modalidad de gasto operativo (OPEX). Cada registro representa una terna contable estructurada (`CECO`, `Cuenta`, `Área Funcional`) exigida para imputaciones contables en SAP FI/CO. |
| **RN-MAS-022** | Validación Presupuestal OPEX y Asignación de Línea | Ninguna obra o subproyecto clasificado como OPEX puede vincularse a una línea presupuestaria ni emitir órdenes de compra si carece de una combinatoria contable activa (`estado = 1`) en el catálogo. |
| **RN-GLO-001** | Auditoría Inmutable | Todo registro visualizado en el catálogo refleja de forma inalterable el autor (`usuario_registro`), el timestamp de creación (`fecha_registro`) y el estado de vigencia actual. |
| **RN-GLO-002** | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y token JWT con scope `mas_despliegue:presupuesto:combinatoria_opex:read` emitido por el Identity Provider corporativo. |

### 3.2. Catálogo Oficial de Mensajes del Sistema

| Código | Tipo | Texto Oficial del Mensaje | Contexto Funcional |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-SUC-058` | Informativo | *Catálogo de combinatorias OPEX consultado exitosamente. Se encontraron {total} registros.* | Notificación tras la carga de registros en la grilla. |
| `MSG-MAS-CMB-001` | Error | *Su sesión ha expirado, ingrese nuevamente.* | Bloqueo por token JWT expirado o inválido (HTTP 401). |
| `MSG-MAS-ERR-058` | Advertencia | *No se encontraron combinatorias contables para los criterios de búsqueda especificados.* | Búsqueda filtrada que retorna 0 coincidencias. |
| `MSG-MAS-SEC-002` | Error | *Acceso denegado: no cuenta con privilegios para consultar combinatorias contables OPEX.* | Denegación por ausencia de scope o rol requerido (HTTP 403). |

### 3.3. Comportamiento UI/UX y Matriz de Controles

```text
Ruta: /presupuesto/linea-opex/combinatorias
Controles Principales:
- pnlFiltrosCombinatoriaOpex: Barra superior con filtros txtFiltroCeco, txtFiltroCuenta, txtFiltroAreaFuncional.
- btnFiltrarCombinatorias: Ejecuta la consulta combinada.
- btnLimpiarFiltros: Restablece los inputs y recarga la lista completa.
- btnAbrirModalRegistro: Abre diálogo de alta unitaria (#modalAddCombinatoria - HU-MAS-059).
- btnAbrirModalImportacion: Abre diálogo de importación batch (#modalImportComb - HU-MAS-060).
- tblCombinatoriasOpex: Grilla de datos con columnas (NRO, CECO, CUENTA, ÁREA FUNCIONAL, ESTADO, USUARIO REG., FECHA REG.).
- bdgEstadoCombinatoria: Badge verde 'ACTIVO' o gris 'INACTIVO'.
- spnCargandoCombinatorias: Spinner reactivo durante la petición HTTP.
```

### 3.4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Combinatorias OPEX"]) --> ValidaPermisos{"¿Usuario autenticado<br>y con scope read?"}
    ValidaPermisos -- No --> DeniegaAcceso["Mostrar MSG-MAS-SEC-002 / HTTP 403 Forbidden"]
    DeniegaAcceso --> FinError(["🔴 Acceso Bloqueado"])

    ValidaPermisos -- Sí --> CargaInicial["Invocación GET /presupuesto/combinatorias-opex (Página 1, Size=25)"]
    CargaInicial --> MuestraGrilla["Renderizar Grilla tblCombinatoriasOpex:<br>NRO | CECO | CUENTA | ÁREA FUNCIONAL | ESTADO | USUARIO | FECHA"]
    MuestraGrilla --> MuestraToast["Desplegar MSG-MAS-SUC-058 con total de registros"]

    MuestraGrilla --> Interaccion{"Acción del Usuario"}
    
    Interaccion -- Filtrar por CECO / Cuenta / Área --> AplicaFiltros["Gestor ingresa criterios en inputs y presiona 'Filtrar'"]
    AplicaFiltros --> ConsultaFiltrada["GET con query params ceco, cuenta, areaFuncional"]
    ConsultaFiltrada --> HayResultados{"¿Existen registros?"}
    HayResultados -- Sí --> MuestraGrilla
    HayResultados -- No --> MuestraVacio["Desplegar estado vacío con MSG-MAS-ERR-058"]
    MuestraVacio --> Interaccion

    Interaccion -- Limpiar Filtros --> ResetFiltros["Limpiar inputs y restablecer consulta inicial"]
    ResetFiltros --> CargaInicial

    Interaccion -- Clic en 'Nueva Combinatoria' --> AbreAlta["Abrir Modal de Alta Unitaria (HU-MAS-059)"]
    Interaccion -- Clic en 'Carga Masiva' --> AbreCarga["Abrir Modal de Importación Batch Excel (HU-MAS-060)"]
```

### 3.5. Criterios de Aceptación BDD (Cucumber / Gherkin)

```gherkin
@HU-MAS-058 @smoke @happy_path
Escenario: Consulta general exitosa del catálogo de combinatorias contables OPEX
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:combinatoria_opex:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex/combinatorias"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblCombinatoriasOpex" con las combinatorias contables registradas
  Y muestra las columnas NRO, CECO, CUENTA, ÁREA FUNCIONAL, ESTADO, USUARIO REG. y FECHA REG.
  Y emite la notificación oficial "MSG-MAS-SUC-058" con el recuento total de registros

@HU-MAS-058 @happy_path @filtering
Escenario: Filtrado específico de combinatorias por Centro de Costos
  Dado que el usuario se encuentra en la consola de combinatorias contables
  Cuando ingresa "PEN100200" en el campo "txtFiltroCeco" y hace clic en "btnFiltrarCombinatorias"
  Entonces el sistema envía la solicitud con el parámetro de búsqueda
  Y actualiza la grilla mostrando exclusivamente las combinatorias cuyo CECO coincide con el criterio ingresado

@HU-MAS-058 @negative @security
Escenario: Bloqueo de acceso por sesión expirada o credenciales inválidas
  Dado que la sesión del usuario ha expirado
  Cuando intenta interactuar con la consola de combinatorias OPEX
  Entonces el sistema intercepta la petición con código HTTP 401 Unauthorized
  Y redirige al usuario a la pantalla de login con el mensaje "MSG-MAS-CMB-001"

@HU-MAS-058 @alternative @empty
Escenario: Búsqueda sin coincidencias en el catálogo de combinatorias
  Dado que el usuario ingresa un criterio de búsqueda inexistente en "txtFiltroCuenta"
  Cuando hace clic en "btnFiltrarCombinatorias"
  Entonces la grilla se visualiza vacía y muestra el mensaje informativo "MSG-MAS-ERR-058"
```

---

## 4. Especificación Técnica Nuclear

### 4.1. Contrato de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Catálogo de Combinatorias Contables OPEX (+Despliegue)
  version: 1.0.0
  description: Endpoints para consulta paginada, filtrado y detalle de combinatorias contables OPEX (CECO, Cuenta, Área Funcional).
servers:
  - url: https://api.despliegue.telefonica.com.pe/ms-obras-mas-despliegue/api/v1
    description: Gateway AWS
paths:
  /presupuesto/combinatorias-opex:
    get:
      tags:
        - Combinatorias Contables OPEX
      summary: Consultar catálogo de combinatorias OPEX con paginación y filtros
      operationId: listarCombinatoriasOpex
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:combinatoria_opex:read
      parameters:
        - name: ceco
          in: query
          description: Filtro por código de Centro de Costos (coincidencia parcial)
          required: false
          schema:
            type: string
            example: "PEN100200"
        - name: cuenta
          in: query
          description: Filtro por código de Cuenta Contable
          required: false
          schema:
            type: string
            example: "63111001"
        - name: areaFuncional
          in: query
          description: Filtro por Área Funcional
          required: false
          schema:
            type: string
            example: "AF01"
        - name: estado
          in: query
          description: Filtro por estado (1=ACTIVO, 0=INACTIVO)
          required: false
          schema:
            type: integer
            enum: [0, 1]
            default: 1
        - name: page
          in: query
          description: Número de página (base 0)
          required: false
          schema:
            type: integer
            default: 0
        - name: size
          in: query
          description: Tamaño de página
          required: false
          schema:
            type: integer
            default: 25
        - name: sort
          in: query
          description: Criterio de ordenamiento
          required: false
          schema:
            type: string
            default: "fechaRegistro,desc"
      responses:
        '200':
          description: Listado paginado de combinatorias contables
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PaginaCombinatoriaOpexDTO'
        '401':
          $ref: '#/components/responses/NoAutorizado'
        '403':
          $ref: '#/components/responses/Prohibido'
        '500':
          $ref: '#/components/responses/ErrorInterno'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:combinatoria_opex:read: Consulta del catálogo de combinatorias contables

  schemas:
    PaginaCombinatoriaOpexDTO:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/CombinatoriaOpexDTO'
        pageNumber:
          type: integer
          example: 0
        pageSize:
          type: integer
          example: 25
        totalElements:
          type: integer
          example: 142
        totalPages:
          type: integer
          example: 6
        last:
          type: boolean
          example: false

    CombinatoriaOpexDTO:
      type: object
      properties:
        idCombinatoria:
          type: integer
          example: 1045
        ceco:
          type: string
          example: "PEN100200"
        cuenta:
          type: string
          example: "63111001"
        areaFuncional:
          type: string
          example: "AF01"
        estado:
          type: integer
          description: "1 = ACTIVO, 0 = INACTIVO"
          example: 1
        usuarioRegistro:
          type: string
          example: "calvarado"
        fechaRegistro:
          type: string
          format: date-time
          example: "2026-10-15T14:30:00Z"

    ErrorRespuestaDTO:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        codigo:
          type: string
          example: "MSG-MAS-SEC-002"
        mensaje:
          type: string
          example: "Acceso denegado: no cuenta con privilegios para consultar combinatorias contables OPEX."

  responses:
    NoAutorizado:
      description: Token JWT expirado o no enviado
    Prohibido:
      description: El token no posee el scope requerido
    ErrorInterno:
      description: Error inesperado en el servidor
```

### 4.2. Modelos de Dominio y DTOs (Java 21 Records)

```java
package com.telefonica.masdespliegue.presupuesto.dto;

import java.time.Instant;
import java.util.List;

public final class CombinatoriaOpexDTOs {

    private CombinatoriaOpexDTOs() {}

    public record CombinatoriaOpexResponse(
        Long idCombinatoria,
        String ceco,
        String cuenta,
        String areaFuncional,
        Integer estado,
        String usuarioRegistro,
        Instant fechaRegistro
    ) {}

    public record FiltroCombinatoriaRequest(
        String ceco,
        String cuenta,
        String areaFuncional,
        Integer estado
    ) {}

    public record PaginaRespuesta<T>(
        List<T> content,
        int pageNumber,
        int pageSize,
        long totalElements,
        int totalPages,
        boolean last
    ) {}
}
```

### 4.3. Persistencia Relacional (PostgreSQL Aurora / DDL)

```sql
-- DDL Catálogo de Combinatorias Contables OPEX
CREATE TABLE IF NOT EXISTS combinatoria_opex (
    id_combinatoria BIGSERIAL PRIMARY KEY,
    ceco VARCHAR(30) NOT NULL,
    cuenta VARCHAR(30) NOT NULL,
    area_funcional VARCHAR(30) NOT NULL,
    estado SMALLINT NOT NULL DEFAULT 1, -- 1: ACTIVO, 0: INACTIVO
    id_usuario_registro VARCHAR(60) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_combinatoria_terna UNIQUE (ceco, cuenta, area_funcional)
);

CREATE INDEX IF NOT EXISTS idx_combinatoria_opex_busqueda 
ON combinatoria_opex (ceco, cuenta, area_funcional, estado);

CREATE INDEX IF NOT EXISTS idx_combinatoria_opex_fecha 
ON combinatoria_opex (fecha_registro DESC);
```

### 4.4. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as "Analista GETEC / Supervisor Finanzas"
    participant Front as "FrontEnd Angular 18+"
    participant Gateway as "AWS API Gateway"
    participant MS as "ms-obras-mas-despliegue"
    participant Aurora as "Aurora PostgreSQL"

    Usuario ->> Front: Ingresa a /presupuesto/linea-opex/combinatorias
    Front ->> Gateway: GET /presupuesto/combinatorias-opex?page=0&size=25 (Token JWT)
    Gateway ->> MS: Valida Scope 'mas_despliegue:presupuesto:combinatoria_opex:read'
    MS ->> Aurora: SELECT * FROM combinatoria_opex WHERE estado=1 ORDER BY fecha_registro DESC LIMIT 25
    Aurora -->> MS: Listado de 25 registros y conteo total
    MS -->> Gateway: 200 OK (PaginaCombinatoriaOpexDTO)
    Gateway -->> Front: 200 OK
    Front -->> Usuario: Renderiza grilla con columnas y badge ACTIVO

    Usuario ->> Front: Digita CECO 'PEN100200' y presiona 'btnFiltrarCombinatorias'
    Front ->> Gateway: GET /presupuesto/combinatorias-opex?ceco=PEN100200&page=0&size=25
    Gateway ->> MS: Reenvía consulta con filtro
    MS ->> Aurora: SELECT * FROM combinatoria_opex WHERE ceco ILIKE '%PEN100200%' AND estado=1
    Aurora -->> MS: Registros filtrados
    MS -->> Gateway: 200 OK
    Gateway -->> Front: 200 OK
    Front -->> Usuario: Actualiza grilla con resultados coincidentes y toast MSG-MAS-SUC-058
```

---

## 5. Matriz de Trazabilidad y Validación (RTM)

| ID Caso de Prueba | Escenario Evaluado | Regla Validada | Resultado Esperado | Severidad |
| :--- | :--- | :--- | :--- | :--- |
| **TC-MAS-058-01** | Consulta general de combinatorias con paginación | RN-MAS-010 | Retorna HTTP 200 con listado ordenado por fecha de registro descendente | Crítica |
| **TC-MAS-058-02** | Filtrado por coincidencia parcial en CECO | Usabilidad | Retorna exclusivamente registros que contienen la cadena consultada | Alta |
| **TC-MAS-058-03** | Filtrado por Cuenta Contable | Usabilidad | Retorna combinatorias que coinciden con la cuenta contable ingresada | Alta |
| **TC-MAS-058-04** | Filtrado por Área Funcional | Usabilidad | Retorna combinatorias que coinciden con el área funcional indicada | Alta |
| **TC-MAS-058-05** | Búsqueda sin coincidencias | UI/UX | Grilla vacía con notificación `MSG-MAS-ERR-058` | Media |
| **TC-MAS-058-06** | Acceso sin token JWT o sesión expirada | RN-GLO-002 | Intercepción con HTTP 401 y redirección a login con `MSG-MAS-CMB-001` | Crítica |
| **TC-MAS-058-07** | Acceso con token carente del scope requerido | RN-GLO-002 | Retorna HTTP 403 Forbidden con `MSG-MAS-SEC-002` | Crítica |
| **TC-MAS-058-08** | Verificación de inmutabilidad de autoría y fecha | RN-GLO-001 | Grilla despliega exactamente `usuario_registro` y `fecha_registro` inalterables | Alta |
| **TC-MAS-058-09** | Restablecimiento de filtros (Limpiar Filtros) | UI/UX | Inputs limpios y grilla recargada con la totalidad de registros activos | Menor |

