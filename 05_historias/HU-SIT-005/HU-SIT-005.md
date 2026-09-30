---
id: HU-SIT-005
title: Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  storage: Amazon S3
---

# HU-SIT-005 -- Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Despliegue Móvil / Administrador de Soporte de Infraestructura (`ROLE_ADMIN`, `ROLE_DESPLIEGUE_MOVIL_GESTOR`)
* **Quiero:** Cargar un archivo estructurado en Excel (`.xlsx`) o CSV (`.csv`) con múltiples Códigos Únicos y sus atributos técnicos, validar su consistencia mediante un asistente guiado de 3 pasos (Wizard) y ejecutar la actualización en lote de los registros conformes
* **Para:** Actualizar masivamente el inventario de sitios en minutos ante campañas de regularización técnica (adecuación de torres, titularidad o inspecciones), evitando la edición manual individual, mitigando el error humano y asegurando consistencia estricta contra los catálogos oficiales descargables

## 2. Reglas de Negocio (RN)
* `RN-SIT-032` [Existencia y Validación de Sitio]: Todo Código Único a actualizar debe existir previamente en el inventario activo de Sites Inventory. Sitios inexistentes o pertenecientes a Búsqueda y Saneamiento (BYS) no regularizados se rechazan individualmente con `MSG-SIT-ERR-014` ("No se pudo procesar ya que no existe o pertenece a BYS").
* `RN-SIT-033` [Validación Estricta contra Catálogos]: Los valores textuales deben coincidir exactamente con los catálogos oficiales descargables. Cualquier discrepancia ortográfica o valor no catalogado se marca con error `MSG-SIT-ERR-015` ("El valor no coincide con nuestro catalogo, por favor verifique: [VALOR]").
* `RN-SIT-034` [Obligatoriedad de Campos Clave]: El campo `Codigo Unico` es estrictamente mandatorio e ineludible. Si la plantilla incluye columnas de inspección (`Tipo inspección` y `Fecha inspección`), ambas son obligatorias (`MSG-SIT-ERR-016`). Si no incluye inspección, los demás atributos son opcionales para permitir actualización parcial.
* `RN-SIT-035` [Procesamiento Parcial Seguro]: En el Paso 3 se persisten única y exclusivamente los registros con estado `OK` validado. Las filas con `ERROR` se omiten automáticamente sin cancelar las filas válidas.
* `RN-SIT-036` [Bitácora de Auditoría de Importación Masiva]: Todo cambio ejecutado genera registros en la bitácora histórica (`sitio_auditoria_log`) consignando usuario, timestamp UTC, valores anteriores y nuevos, y etiquetando el canal de origen como `"IMPORTACIÓN MASIVA"`.

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Roles Autorizados:** `ROLE_ADMIN`, `ROLE_DESPLIEGUE_MOVIL_GESTOR`
* **OAuth2 / JWT Scope:** `sites-inventory:masivo:importar`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint 1: Carga y Pre-procesamiento de Archivo (Paso 1)
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/subir`
* **Content-Type:** `multipart/form-data`
* **Parámetros:**
  - `entidad` (String): Entidad objetivo seleccionada (ej: `LEYENDA_TORRE`, de las 24 casuísticas).
  - `archivo` (MultipartFile): Archivo `.xlsx` o `.csv` (máximo 1 MB / hasta 15,000 filas).
* **Response 200 OK:**
```json
{
  "idSesionCarga": "e81d7f12-25b4-4b5d-9c31-c06283b66412",
  "codigo": "MSG-SIT-INF-005",
  "mensaje": "Archivo procesado.",
  "columnasDetectadas": [
    "Codigo Unico",
    "Ubicación de torre",
    "Clasificación de torre",
    "Tipo de torre",
    "Altura de torre",
    "Altura de edificio",
    "Mimetizado tipo",
    "Mimetizado",
    "Tipo inspección",
    "Fecha inspección"
  ],
  "totalFilasDetectadas": 150
}
```

#### Endpoint 2: Verificación y Validación de Filas (Paso 2)
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/validar`
* **Content-Type:** `application/json`
* **Request Body:**
```json
{
  "columnasMapeadas": {
    "codigoUnico": "Codigo Unico",
    "ubicacionTorre": "Ubicación de torre",
    "clasificacionTorre": "Clasificación de torre",
    "tipoTorre": "Tipo de torre",
    "alturaTorre": "Altura de torre",
    "alturaEdificio": "Altura de edificio",
    "mimetizadoTipo": "Mimetizado tipo",
    "mimetizado": "Mimetizado",
    "tipoInspeccion": "Tipo inspección",
    "fechaInspeccion": "Fecha inspección"
  }
}
```
* **Response 200 OK:**
```json
{
  "idSesionCarga": "e81d7f12-25b4-4b5d-9c31-c06283b66412",
  "totalRegistros": 150,
  "cantidadCorrectos": 147,
  "cantidadErrores": 3,
  "mensajeResumen": "Tabla de resultados: Cantidad de errores: 3",
  "resultados": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estado": "OK",
      "observacion": null
    },
    {
      "fila": 3,
      "codigoUnico": "JU00859",
      "estado": "ERROR",
      "observacion": "Ubicación de torre - El valor no coincide con nuestro catalogo, por favor verifique: INDOR"
    }
  ]
}
```

#### Endpoint 3: Confirmación e Inicio de Importación (Paso 3)
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/confirmar`
* **Response 200 OK:**
```json
{
  "codigo": "MSG-SIT-SUC-003",
  "mensaje": "Se han actualizado correctamente 147 registros de Códigos Únicos.",
  "idSesionCarga": "e81d7f12-25b4-4b5d-9c31-c06283b66412",
  "totalActualizados": 147,
  "totalOmitidos": 3,
  "fechaEjecucion": "2026-09-30T17:15:00Z"
}
```

### 3.3 Eventos Kafka MSK
* **Topic:** `hublean.sites-inventory.sitios-importados-masivo.v1`
* **Key:** `idSesionCarga`

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Carga, validación con errores de catálogo y confirmación parcial segura
* **Dado que** un Gestor de Despliegue con rol `ROLE_DESPLIEGUE_MOVIL_GESTOR` sube un archivo `.xlsx` de "Leyenda de torre" con 150 registros
* **Cuando** ejecuta la acción "VERIFICAR Y VALIDAR" en el Paso 2
* **Entonces** el sistema identifica 147 filas con estado `OK` y 3 filas con estado `ERROR` mostrando el badge rojo con mensaje `"Tabla de resultados: Cantidad de errores: 3"`
* **Y cuando** el gestor pulsa "CONFIRMAR Y COMENZAR IMPORTACIÓN" en el Paso 3
* **Entonces** el sistema persiste exactamente las 147 filas válidas con estado `ACTUALIZADO CORRECTAMENTE`, omite las 3 con error y genera las bitácoras con canal `"IMPORTACIÓN MASIVA"`.

### Escenario 2: Rechazo de sitio inexistente o perteneciente a B&S
* **Dado que** una fila del archivo importado contiene el código `BYS00129` que no está formalizado como Código Único
* **Cuando** se ejecuta la validación del Paso 2
* **Entonces** la fila se marca con estado `ERROR` y observación `"No se pudo procesar ya que no existe o pertenece a BYS"`.

## 5. Evidencias y Diagramas

```mermaid
flowchart TD
    Inicio(["🟢 Paso 1: Importar archivo"]) --> SelectEntidad["Seleccionar entidad (24 opciones) y archivo .xlsx/.csv"]
    SelectEntidad --> ClicContinuar{"¿Archivo válido y < 1 MB?"}
    ClicContinuar -- No --> ErrorArchivo["Mostrar error de formato/tamaño"]
    ClicContinuar -- Sí --> Paso2["Paso 2: Verificar y validar"]
    Paso2 --> MapeoCol["Mapear / deseleccionar columnas"]
    MapeoCol --> ValidarFilas["Ejecutar validación de catálogo y existencia"]
    ValidarFilas --> GrillaResultados["Desplegar tabla: Registros OK / ERROR"]
    GrillaResultados --> Paso3["Paso 3: Confirmar e iniciar importación"]
    Paso3 --> ConfirmarModal{"¿Confirma importación?"}
    ConfirmarModal -- Sí --> EjecutarBatch["Persistir registros OK en BD + Auditar"]
    EjecutarBatch --> Fin(["🔴 Grilla final con estado definitivo"])
```

### Evidencias de Pantalla (Assets)
- Pantalla Inicial Paso 1: ![Paso 1](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)
- Plantilla Excel Leyenda Torre: ![Plantilla](assets/plantilla_ejemplo_actualizacion_leyenda_torre.png)
- Validación Paso 2: ![Paso 2](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)
- Resultados Paso 3: ![Paso 3](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)
