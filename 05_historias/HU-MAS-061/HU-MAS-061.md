---
id: "HU-MAS-061"
title: "Consola de Consulta y Visualización de Enlaces Subproyecto - Línea OPEX"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-CONF-SUBPROY"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-058"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexFaseSubproyecto"
  permission_db_id: 319
  endpoint: "/getLineaOpexFaseSubproyecto"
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

# Historia de Usuario HU-MAS-061: Consola de Consulta y Visualización de Enlaces Subproyecto - Línea OPEX

---

## 1. Resumen Ejecutivo y Metadatos

| Atributo | Detalle |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-061` |
| **Título** | Consola de Consulta y Visualización de Enlaces Subproyecto - Línea OPEX |
| **Épica Madre** | `HL-134` (Gestión Administrativa de Órdenes de Compra y Finanzas CAPEX/OPEX) |
| **Módulo Funcional** | Administrativo / Presupuesto y Finanzas OPEX / Configuración Subproyecto - Línea OPEX |
| **Dominio / Bounded Context** | `mas_despliegue` (Subdominio: Presupuesto y Finanzas OPEX) |
| **Actores Principales** | Analista GETEC, Supervisor Financiero OPEX, Gestor Móvil Telefónica, Gestor Integratel |
| **Flujo de Negocio** | `FLUJO-MAS-ADM-PRE-CONF-SUBPROY` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md`) |
| **Microservicio Target** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Estimación y Complejidad** | Media / **6.00 Story Points** (20.00 horas ideales) |
| **Estado** | `Validado Funcional` |

### 1.1. Propósito de Negocio
En los proyectos de infraestructura de telecomunicaciones ejecutados bajo gasto operativo (**OPEX**) en Más Despliegue, cada obra técnica pertenece a un **Subproyecto** y debe imputarse contablemente a una **Línea de Presupuesto OPEX** anualizada (fase) vinculada a una terna contable (**CECO**, **Cuenta Contable** y **Área Funcional**).

Sin esta vinculación explícita y formalizada, los sistemas de cotización y despacho no pueden emitir órdenes de compra ni autorizar compromisos de gasto corriente en SAP ERP. La presente historia de usuario proporciona la consola centralizada de consulta, auditoría y filtrado multicriterio que permite a los analistas financieros de GETEC y supervisores de finanzas visualizar la matriz completa de asignaciones vigentes entre subproyectos técnicos y sus líneas OPEX, sirviendo además como punto de control operativo para el alta unitaria (`HU-MAS-062`), carga masiva (`HU-MAS-063`) y desvinculación (`HU-MAS-064`).

---

## 2. Contexto de Negocio y Criterios de Éxito

### 2.1. Formato Estándar Ágil
```text
COMO:    Analista GETEC o Supervisor Financiero OPEX responsable del control presupuestario,
QUIERO:  Consultar, filtrar por Subproyecto, Línea OPEX y Fase Anual, y visualizar en una grilla interactiva las relaciones activas entre los subproyectos técnicos y sus combinatorias de financiamiento de gasto operativo,
PARA:    Monitorear y auditar la correcta parametrización presupuestaria de las obras de Planta Interna y Despliegue Móvil, asegurando que cada subproyecto disponga de una línea de gasto corriente homologada ante SAP para autorizar compras y cotizaciones.
```

### 2.2. Criterios de Éxito
1. **Grilla Paginada de Enlaces:** Visualización en alta densidad de las asignaciones activas mostrando: Subproyecto, Línea OPEX, Fase Anual, CECO, Cuenta Contable y Área Funcional.
2. **Filtrado Multicriterio Dinámico:** Selectores desplegables reactivos (`cboFiltroSubproyecto`, `cboFiltroLineaOpex`, `cboFiltroFase`) con soporte de autocompletado y limpieza rápida.
3. **Control Presupuestal Bloqueante (`RN-MAS-022`):** La existencia de la asignación en esta matriz valida de forma previa la emisión de órdenes de compra en el flujo operativo de Más Despliegue.
4. **Auditoría Inmutable (`RN-GLO-001`):** Trazabilidad completa de usuario de registro y timestamp original de creación.
5. **Seguridad y Control de Acceso (`RN-GLO-002`):** Protección del endpoint y la vista bajo el scope OAuth2 `mas_despliegue:presupuesto:subproyecto_linea:read`.
6. **Hub Operativo de Mantenimiento:** Punto de navegación hacia la asignación unitaria (`HU-MAS-062`), carga batch (`HU-MAS-063`) y acción directa de desvinculación (`HU-MAS-064`).

---

## 3. Especificación Funcional Nuclear

### 3.1. Reglas de Negocio Aplicables

| Código | Nombre de Regla | Definición y Comportamiento Funcional |
| :--- | :--- | :--- |
| **RN-MAS-010** | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Toda vinculación gobernada por este módulo aplica exclusivamente para obras de gasto operativo (OPEX), asociando subproyectos a ternas contables de gasto (`CECO`, `Cuenta`, `Área Funcional`). |
| **RN-MAS-022** | Validación Presupuestal OPEX y Asignación de Línea | La existencia de un enlace activo en esta matriz es condición mandatoria para autorizar la creación, cotización y emisión de órdenes de compra en obras OPEX. La ausencia de enlace bloquea la generación de la OC. |
| **RN-GLO-001** | Auditoría Inmutable | Todo enlace visualiza de forma transparente e inalterable la fecha y el usuario de registro original para propósitos de fiscalización contable. |
| **RN-GLO-002** | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y token JWT con scope `mas_despliegue:presupuesto:subproyecto_linea:read`. |

### 3.2. Catálogo Oficial de Mensajes del Sistema

| Código | Tipo | Texto Oficial del Mensaje | Contexto Funcional |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-SUC-061` | Informativo | *Configuraciones de subproyecto y línea OPEX consultadas exitosamente. Se encontraron {total} registros.* | Feedback emitido al completar la carga de asignaciones en la grilla. |
| `MSG-MAS-CFS-001` | Error | *Su sesión ha expirado, ingrese nuevamente.* | Bloqueo por sesión caducada o token JWT inválido (HTTP 401). |
| `MSG-MAS-ERR-061` | Advertencia | *No se encontraron configuraciones de subproyecto para los criterios de búsqueda especificados.* | Notificación visual cuando los filtros seleccionados no arrojan resultados. |
| `MSG-MAS-SEC-002` | Error | *Acceso denegado: no cuenta con privilegios para consultar configuraciones de línea OPEX.* | Denegación por ausencia de rol o scope requerido (HTTP 403). |

### 3.3. Comportamiento UI/UX y Matriz de Controles

```text
Ruta: /presupuesto/linea-opex/subproyectos
Controles Principales:
- pnlFiltrosSubproyectoLinea: Barra superior con selectores cboFiltroSubproyecto, cboFiltroLineaOpex, cboFiltroFase.
- btnFiltrarEnlaces: Ejecuta la consulta combinada.
- btnLimpiarFiltros: Restablece los desplegables y recarga la totalidad de asignaciones activas.
- btnAbrirModalAsignacion: Abre diálogo de asignación unitaria (#modalAddSubproyectoLinea - HU-MAS-062).
- btnAbrirModalImportacion: Abre diálogo de carga masiva Excel (#modalImportSubproy - HU-MAS-063).
- tblEnlacesSubproyectoLinea: Grilla de datos con columnas (SUBPROYECTO, LÍNEA OPEX, FASE, CECO, CUENTA, ÁREA FUNCIONAL, ACCIÓN).
- icnAccionDesvincular: Icono de papelera en cada fila para abrir el modal de confirmación de desvinculación (HU-MAS-064).
- spnCargandoEnlaces: Spinner integrado sobre la grilla durante la petición asíncrona.
```

### 3.4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Configuración Subproyecto - Línea OPEX"]) --> ValidaPermisos{"¿Usuario autenticado<br>y con scope read?"}
    ValidaPermisos -- No --> DeniegaAcceso["Mostrar MSG-MAS-SEC-002 / HTTP 403 Forbidden"]
    DeniegaAcceso --> FinError(["🔴 Acceso Bloqueado"])

    ValidaPermisos -- Sí --> CargaCatalogos["Cargar catálogos para filtros (Subproyectos, Líneas OPEX, Fases)"]
    CargaCatalogos --> CargaInicial["Invocación GET /presupuesto/subproyectos-lineas (Página 1, Size=25)"]
    CargaInicial --> MuestraGrilla["Renderizar Grilla tblEnlacesSubproyectoLinea:<br>SUBPROYECTO | LÍNEA OPEX | FASE | CECO | CUENTA | ÁREA FUNCIONAL | ACCIÓN"]
    MuestraGrilla --> MuestraToast["Desplegar MSG-MAS-SUC-061 con total de registros"]

    MuestraGrilla --> Interaccion{"Acción del Usuario"}
    
    Interaccion -- Seleccionar Filtros --> AplicaFiltros["Gestor elige Subproyecto, Línea o Fase y pulsa 'Filtrar'"]
    AplicaFiltros --> ConsultaFiltrada["GET con query params idSubproyecto, idLineaOpex, idFase"]
    ConsultaFiltrada --> HayResultados{"¿Existen asignaciones?"}
    HayResultados -- Sí --> MuestraGrilla
    HayResultados -- No --> MuestraVacio["Desplegar estado vacío con MSG-MAS-ERR-061"]
    MuestraVacio --> Interaccion

    Interaccion -- Limpiar Filtros --> ResetFiltros["Limpiar selectores y recargar consulta inicial"]
    ResetFiltros --> CargaInicial

    Interaccion -- Clic en 'Asignar Subproyecto' --> AbreAsignacion["Abrir Modal de Asignación Unitaria (HU-MAS-062)"]
    Interaccion -- Clic en 'Carga Masiva' --> AbreCarga["Abrir Modal de Carga Masiva Excel (HU-MAS-063)"]
    Interaccion -- Clic en Icono Papelera --> AbreDesvinculacion["Abrir Diálogo de Confirmación de Desvinculación (HU-MAS-064)"]
```

### 3.5. Criterios de Aceptación BDD (Cucumber / Gherkin)

```gherkin
@HU-MAS-061 @smoke @happy_path
Escenario: Consulta general exitosa de configuraciones de Subproyecto y Línea OPEX
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:subproyecto_linea:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex/subproyectos"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblEnlacesSubproyectoLinea" con las asignaciones registradas
  Y muestra las columnas SUBPROYECTO, LÍNEA OPEX, FASE, CECO, CUENTA, ÁREA FUNCIONAL y ACCIÓN
  Y emite la notificación oficial "MSG-MAS-SUC-061" con el recuento total de registros

@HU-MAS-061 @happy_path @filtering
Escenario: Filtrado de configuraciones por Subproyecto específico
  Dado que el usuario se encuentra en la consola de configuraciones de subproyecto
  Cuando selecciona el subproyecto "MÓVIL PIN 2026" en "cboFiltroSubproyecto" y pulsa "btnFiltrarEnlaces"
  Entonces el sistema consulta al backend con el filtro seleccionado
  Y actualiza la grilla mostrando únicamente los enlaces pertenecientes a dicho subproyecto

@HU-MAS-061 @negative @security
Escenario: Bloqueo de acceso por sesión expirada
  Dado que la sesión del usuario ha expirado
  Cuando intenta interactuar con la consola de configuraciones
  Entonces el sistema intercepta la petición con código HTTP 401 Unauthorized
  Y redirige al usuario a la pantalla de login con el mensaje "MSG-MAS-CFS-001"

@HU-MAS-061 @alternative @empty
Escenario: Búsqueda sin registros coincidentes en la matriz
  Dado que el usuario selecciona una combinación de filtros sin asignaciones registradas
  Cuando presiona "btnFiltrarEnlaces"
  Entonces la grilla se visualiza vacía y muestra el mensaje informativo "MSG-MAS-ERR-061"
```

---

## 4. Especificación Técnica Nuclear

### 4.1. Contrato de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Enlaces Subproyecto - Línea OPEX (+Despliegue)
  version: 1.0.0
  description: Endpoints para consulta, filtrado y catálogos de vinculaciones Subproyecto - Línea OPEX y Combinatoria Contable.
servers:
  - url: https://api.despliegue.telefonica.com.pe/ms-obras-mas-despliegue/api/v1
    description: Gateway AWS
paths:
  /presupuesto/subproyectos-lineas:
    get:
      tags:
        - Configuración Subproyecto - Línea OPEX
      summary: Consultar matriz de configuraciones con paginación y filtros
      operationId: listarSubproyectosLineas
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:subproyecto_linea:read
      parameters:
        - name: idSubproyecto
          in: query
          description: Filtro por ID del subproyecto
          required: false
          schema:
            type: integer
            example: 102
        - name: idLineaOpex
          in: query
          description: Filtro por ID de la línea OPEX
          required: false
          schema:
            type: integer
            example: 15
        - name: idFase
          in: query
          description: Filtro por ID de la fase anual
          required: false
          schema:
            type: integer
            example: 2026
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
      responses:
        '200':
          description: Listado paginado de asignaciones
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PaginaSubproyectoLineaDTO'
        '401':
          $ref: '#/components/responses/NoAutorizado'
        '403':
          $ref: '#/components/responses/Prohibido'

  /presupuesto/subproyectos-lineas/catalogos:
    get:
      tags:
        - Configuración Subproyecto - Línea OPEX
      summary: Obtener listas maestras para poblar los filtros desplegables
      operationId: obtenerCatalogosFiltros
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:subproyecto_linea:read
      responses:
        '200':
          description: Catálogos de subproyectos, líneas OPEX y fases
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CatalogosFiltrosDTO'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:subproyecto_linea:read: Consulta de asignaciones presupuestarias OPEX

  schemas:
    PaginaSubproyectoLineaDTO:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/SubproyectoLineaDetalleDTO'
        pageNumber:
          type: integer
          example: 0
        pageSize:
          type: integer
          example: 25
        totalElements:
          type: integer
          example: 84
        totalPages:
          type: integer
          example: 4
        last:
          type: boolean
          example: false

    SubproyectoLineaDetalleDTO:
      type: object
      properties:
        idRelacion:
          type: integer
          format: int64
          example: 204
        idSubproyecto:
          type: integer
          example: 102
        subproyectoDesc:
          type: string
          example: "MÓVIL PIN 2026"
        idLineaOpex:
          type: integer
          example: 15
        lineaOpexDesc:
          type: string
          example: "LÍNEA SBE MANTENIMIENTO"
        idFase:
          type: integer
          example: 2026
        faseDesc:
          type: string
          example: "2026"
        ceco:
          type: string
          example: "PEN100100"
        cuenta:
          type: string
          example: "601101"
        areaFuncional:
          type: string
          example: "F001"
        estado:
          type: integer
          example: 1
        usuarioRegistro:
          type: string
          example: "calvarado"
        fechaRegistro:
          type: string
          format: date-time
          example: "2026-10-20T11:00:00Z"

    CatalogosFiltrosDTO:
      type: object
      properties:
        subproyectos:
          type: array
          items:
            $ref: '#/components/schemas/ItemCatalogoDTO'
        lineasOpex:
          type: array
          items:
            $ref: '#/components/schemas/ItemCatalogoDTO'
        fases:
          type: array
          items:
            $ref: '#/components/schemas/ItemCatalogoDTO'

    ItemCatalogoDTO:
      type: object
      properties:
        id:
          type: integer
          example: 102
        descripcion:
          type: string
          example: "MÓVIL PIN 2026"

  responses:
    NoAutorizado:
      description: Token JWT expirado o no enviado
    Prohibido:
      description: El token no posee el scope requerido
```

### 4.2. Modelos de Dominio y DTOs (Java 21 Records)

```java
package com.telefonica.masdespliegue.presupuesto.dto;

import java.time.Instant;
import java.util.List;

public final class SubproyectoLineaDTOs {

    private SubproyectoLineaDTOs() {}

    public record SubproyectoLineaDetalleResponse(
        Long idRelacion,
        Integer idSubproyecto,
        String subproyectoDesc,
        Integer idLineaOpex,
        String lineaOpexDesc,
        Integer idFase,
        String faseDesc,
        String ceco,
        String cuenta,
        String areaFuncional,
        Integer estado,
        String usuarioRegistro,
        Instant fechaRegistro
    ) {}

    public record FiltroSubproyectoLineaRequest(
        Integer idSubproyecto,
        Integer idLineaOpex,
        Integer idFase
    ) {}

    public record CatalogosFiltrosResponse(
        List<ItemCatalogo> subproyectos,
        List<ItemCatalogo> lineasOpex,
        List<ItemCatalogo> fases
    ) {
        public record ItemCatalogo(Integer id, String descripcion) {}
    }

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

### 4.3. Persistencia Relacional y Consulta Optimizada (DDL PostgreSQL Aurora)

```sql
-- DDL Matriz de Asignación Subproyecto - Línea OPEX y Combinatoria Contable

CREATE TABLE IF NOT EXISTS subproyecto_lineaopex_combinatoria (
    id_relacion BIGSERIAL PRIMARY KEY,
    id_subproyecto INT NOT NULL,
    id_lineaopex_fase INT NOT NULL,
    id_combinatoria BIGINT NOT NULL,
    estado SMALLINT NOT NULL DEFAULT 1, -- 1: ACTIVO, 0: INACTIVO
    id_usuario_registro VARCHAR(60) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_subproyecto_linea_comb UNIQUE (id_subproyecto, id_lineaopex_fase, id_combinatoria),
    CONSTRAINT fk_subproy_rel FOREIGN KEY (id_subproyecto) REFERENCES subproyecto(id_subproyecto),
    CONSTRAINT fk_lineafase_rel FOREIGN KEY (id_lineaopex_fase) REFERENCES lineaopex_fase(id_lineaopex_fase),
    CONSTRAINT fk_comb_rel FOREIGN KEY (id_combinatoria) REFERENCES combinatoria_opex(id_combinatoria)
);

CREATE INDEX IF NOT EXISTS idx_subproy_linea_busqueda 
ON subproyecto_lineaopex_combinatoria (id_subproyecto, id_lineaopex_fase, estado);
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

    Usuario ->> Front: Ingresa a /presupuesto/linea-opex/subproyectos
    Front ->> Gateway: GET /presupuesto/subproyectos-lineas/catalogos (Token JWT)
    Gateway ->> MS: Reenvía petición con Claims JWT
    MS ->> Aurora: Consulta subproyectos, líneas y fases activas
    Aurora -->> MS: Listas maestras
    MS -->> Gateway: 200 OK (CatalogosFiltrosDTO)
    Gateway -->> Front: 200 OK (Puebla selectores cboFiltro)

    Front ->> Gateway: GET /presupuesto/subproyectos-lineas?page=0&size=25
    Gateway ->> MS: Valida Scope 'mas_despliegue:presupuesto:subproyecto_linea:read'
    MS ->> Aurora: SELECT slc.*, sp.subproyecto_desc, lo.linea_desc, f.fase_desc, c.ceco, c.cuenta, c.area_funcional FROM subproyecto_lineaopex_combinatoria slc JOIN subproyecto sp ON slc.id_subproyecto=sp.id_subproyecto JOIN lineaopex_fase lof ON slc.id_lineaopex_fase=lof.id_lineaopex_fase JOIN combinatoria_opex c ON slc.id_combinatoria=c.id_combinatoria WHERE slc.estado=1 LIMIT 25
    Aurora -->> MS: Registros de asignación
    MS -->> Gateway: 200 OK (PaginaSubproyectoLineaDTO)
    Gateway -->> Front: 200 OK
    Front -->> Usuario: Renderiza grilla tblEnlacesSubproyectoLinea con 7 columnas
```

---

## 5. Matriz de Trazabilidad y Validación (RTM)

| ID Caso de Prueba | Escenario Evaluado | Regla Validada | Resultado Esperado | Severidad |
| :--- | :--- | :--- | :--- | :--- |
| **TC-MAS-061-01** | Consulta general de asignaciones paginadas | RN-MAS-010 | Retorna HTTP 200 con listado paginado y orden cronológico | Crítica |
| **TC-MAS-061-02** | Filtrado por Subproyecto | Usabilidad | Retorna exclusivamente las asignaciones del subproyecto seleccionado | Alta |
| **TC-MAS-061-03** | Filtrado por Fase Anual | Usabilidad | Retorna asignaciones correspondientes al año presupuestario | Alta |
| **TC-MAS-061-04** | Carga de catálogos para selectores | UI/UX | Retorna opciones para subproyectos, líneas OPEX y fases | Media |
| **TC-MAS-061-05** | Búsqueda sin coincidencias | UI/UX | Grilla vacía con notificación `MSG-MAS-ERR-061` | Media |
| **TC-MAS-061-06** | Acceso sin token JWT o sesión caducada | RN-GLO-002 | Intercepción con HTTP 401 y redirección a login con `MSG-MAS-CFS-001` | Crítica |
| **TC-MAS-061-07** | Acceso con token carente del scope requerido | RN-GLO-002 | Retorna HTTP 403 Forbidden con `MSG-MAS-SEC-002` | Crítica |
| **TC-MAS-061-08** | Inmutabilidad de autoría y fecha | RN-GLO-001 | Grilla despliega `usuario_registro` y `fecha_registro` inalterables | Alta |
| **TC-MAS-061-09** | Restablecimiento de filtros (Limpiar) | UI/UX | Desplegables limpios y grilla recargada con todas las asignaciones | Menor |

