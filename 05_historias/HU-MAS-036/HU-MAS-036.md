---
id: HU-MAS-036
title: "Inspección y Descarga de Evidencias Fotográficas y Técnicas de Obra OPEX en AWS S3"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-029"
successor_stories: []
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/tablaEvidenciaAws"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Generated
priority: Medium
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-036 -- Inspección y Descarga de Evidencias Fotográficas y Técnicas de Obra OPEX en AWS S3

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación / Auditoría de Evidencias S3  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 8: Inspección de Evidencias AWS S3)  
> **Ruta Legacy:** `/mCreacionOCItemplan` (Permiso DB: `283`) $\rightarrow$ `/tablaEvidenciaAws`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la capacidad de consulta, inspección visual y descarga segura de evidencias fotográficas y sustentos técnicos de ejecución para obras bajo **Órdenes de Compra OPEX** en Más Despliegue. Permite a los Gestores de Despliegue, Auditores Técnicos y Administradores de Órdenes de Compra abrir un diálogo modal interactivo que lista todas las evidencias almacenadas en **Amazon S3** vinculadas unívocamente al Itemplan (`RN-MAS-003`). El componente ofrece previsualización de metadatos (nombre de archivo, fecha de carga, peso y tipo de evidencia), descarga directa individual mediante URLs presignadas de corta duración (TTL 15 min) y descarga consolidada en formato ZIP, garantizando la inmutabilidad, confidencialidad y auditabilidad de los expedientes de gasto corriente antes de autorizar pagos o certificaciones contables (`RN-GLO-001`, `RN-GLO-002`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor de Despliegue, Auditor Técnico o Administrador de Órdenes de Compra (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Hacer clic sobre el icono de evidencias (carpeta/nube) en cualquier fila de la bandeja de órdenes de compra OPEX, abrir una ventana modal interactiva con la grilla de fotografías y documentos técnicos alojados en Amazon S3, y descargar archivos individuales o el paquete consolidado en ZIP.
* **Para:** Verificar técnica y visualmente la ejecución efectiva de los servicios de transporte y mantenimiento contratados bajo gasto operativo antes de visar la certificación contable de la orden, garantizando la trazabilidad documental y disponibilidad segura en el almacenamiento cloud institucional (`RN-MAS-003`, `RN-GLO-001`, `RN-GLO-002`).

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Proyectos de Despliegue.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Scope OAuth2:** `mas_despliegue:orden_compra_opex:read_evidences`
* **Claims Evaluados (ABAC):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`

### 2.2 Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Consulta"]
        start_node(["🟢 Inicio: Clic en icnVerEvidenciasAws"]) --> open_dialog["🪟 Abrir Componente mdlEvidenciasAwsOpex"]
        open_dialog --> show_spn["⏳ Activar spnCargandoEvidencias"]
    end

    subgraph S2 ["2. Consulta a Repositorio Cloud AWS S3"]
        show_spn --> query_s3["⚙️ Consultar catálogo de evidencias y prefijos en S3"]
        query_s3 --> generate_urls["🔒 Generar URLs Presignadas con TTL 15 min"]
        generate_urls --> render_grid["📊 Renderizar tblEvidenciasAwsOpex en el Modal"]
    end

    subgraph S3 ["3. Interacción y Descarga"]
        render_grid --> check_empty{"¿Existen evidencias registradas?"}
        check_empty -- "No" --> show_empty["ℹ️ MSG-MAS-ADM-014: Sin evidencias fotográficas cargadas"]
        check_empty -- "Sí" --> user_choice{"Acción del Auditor"}
        user_choice -- "Descargar Individual" --> click_single["👆 Clic en btnDescargarEvidenciaIndividual"]
        user_choice -- "Descargar Lote ZIP" --> click_zip["👆 Clic en btnDescargarTodasZip"]
        user_choice -- "Cerrar Diálogo" --> click_close["👆 Clic en btnCerrarModalEvidencias"]
        click_single --> download_single["📥 Descarga directa con URL presignada"]
        click_zip --> download_zip["📦 Compilación y descarga en streaming ZIP"]
        download_single --> end_node(["🔴 Fin: Evidencias OPEX Auditadas"])
        download_zip --> end_node
        click_close --> end_node
        show_empty --> end_node
    end
```

### 2.3 Reglas de Negocio Vinculadas (SSOT)
* **`RN-MAS-003` (Trazabilidad de Evidencias por Itemplan):** Todas las evidencias fotográficas y técnicas están unívocamente indexadas bajo el prefijo del Itemplan en el bucket S3 corporativo de Más Despliegue.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda consulta y descarga de archivos de sustento registra en bitácora la identidad del operador, fecha y recursos consultados.
* **`RN-GLO-002` (Seguridad en Almacenamiento Cloud):** El acceso a los objetos en Amazon S3 se realiza exclusivamente mediante URLs presignadas de corta duración (TTL 15 minutos), manteniendo el bucket en modo estrictamente privado.

---

## 3. Escenarios de Aceptación (BDD / Gherkin)

### Escenario 1: Consulta y Descarga Exitosa de Evidencias en AWS S3 (Happy Path)
* **Dado que** el Auditor Técnico con scope `mas_despliegue:orden_compra_opex:read_evidences` visualiza una solicitud de OC OPEX en la bandeja activa,
* **Cuando** hace clic en el botón `icnVerEvidenciasAws` de la fila,
* **Entonces** el sistema abre el diálogo modal `mdlEvidenciasAwsOpex`,
* **Y** despliega en `tblEvidenciasAwsOpex` la lista de archivos con sus nombres, fechas, tamaños y tipos de evidencia,
* **Y** al pulsar `btnDescargarEvidenciaIndividual`, inicia la descarga del archivo seleccionado mediante la URL presignada.

### Escenario 2: Descarga Masiva de Evidencias en Paquete ZIP
* **Dado que** la obra cuenta con múltiples documentos de sustento en el repositorio S3,
* **Cuando** el usuario pulsa el botón `btnDescargarTodasZip`,
* **Entonces** el backend empaqueta los archivos de forma asíncrona o en streaming,
* **Y** descarga el archivo consolidado `Evidencias_OPEX_{itemplan}.zip` en el navegador del operador.

### Escenario 3: Manejo de Solicitud sin Evidencias Cargadas
* **Dado que** una obra recién registrada aún no registra fotografías ni protocolos cargados por la empresa colaboradora,
* **Cuando** el usuario intenta consultar sus evidencias,
* **Entonces** el modal muestra el mensaje informativo `"La obra seleccionada no registra evidencias fotográficas ni técnicas en el repositorio."` (`MSG-MAS-ADM-014`),
* **Y** mantiene los controles de descarga deshabilitados.

---

## 4. Arquitectura y Diseño Técnico

### 4.1 Contratos de API REST (OpenAPI 3.0)
* **GET `/api/v1/mas-despliegue/orden-compra/opex/obra/{itemplan}/evidencias-s3`:** Retorna la lista de metadatos de evidencias con URLs presignadas (TTL 15 min).
* **GET `/api/v1/mas-despliegue/orden-compra/opex/obra/{itemplan}/evidencias-s3/zip`:** Descarga en streaming el paquete consolidado ZIP con todas las evidencias de la obra.

### 4.2 Modelo de Datos e Indexación en PostgreSQL
* **Consulta en `siom_obra_evidencias`:**
  ```sql
  SELECT id_evidencia, itemplan, nombre_archivo, s3_bucket, s3_key,
         tipo_evidencia, tamanio_bytes, fecha_subida, usuario_subida
  FROM siom_obra_evidencias
  WHERE itemplan = :itemplan
  ORDER BY fecha_subida DESC;
  ```
* **Bitácora de Acceso a Evidencias (`log_auditoria_transaccional`):**
  ```sql
  INSERT INTO log_auditoria_transaccional (
      id_transaccion, entidad, codigo_referencia, accion, detalle, usuario_registro, fecha_registro
  ) VALUES (
      gen_random_uuid(), 'siom_obra_evidencias', :itemplan,
      'CONSULTA_EVIDENCIAS_S3_OPEX', '{"totalEvidencias": 4, "tipo": "OPEX"}',
      :usuarioConsulta, CURRENT_TIMESTAMP
  );
  ```

---

## 5. Trazabilidad, Dependencias y Matriz de Impacto

### 5.1 Enlaces de Trazabilidad
* **Borrador de Entrada:** [`04_borradores/HU-MAS-036/HU-MAS-036-input.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-036/HU-MAS-036-input.md)
* **Especificación Funcional Detallada:** [`05_historias/HU-MAS-036/HU-MAS-036-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-036/HU-MAS-036-funcional.md)
* **Visor Funcional Interactivo:** [`05_historias/HU-MAS-036/HU-MAS-036-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-036/HU-MAS-036-funcional.html)
* **Especificación Técnica Detallada:** [`05_historias/HU-MAS-036/HU-MAS-036-tecnica.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-036/HU-MAS-036-tecnica.md)
* **Visor Técnico Interactivo:** [`05_historias/HU-MAS-036/HU-MAS-036-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-036/HU-MAS-036-tecnica.html)
* **Flujo Maestro:** [`02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md)
* **Matriz de Operaciones:** Fila 37 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv)

