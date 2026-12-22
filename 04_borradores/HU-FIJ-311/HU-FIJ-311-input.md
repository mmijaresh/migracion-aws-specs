---
id: "HU-FIJ-311"
title: "Descarga de Documentos Adjuntos ZIP y Vista de Pre-Diseño en Mapa OPTIMAL ROUTE en CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-044"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
legacy_reference:
  route: "/getConsultaCotizacionInd"
  permission_db_id: 185
  endpoint: "controllers/cf_cotizacion/C_consulta_cotizacion_individual.php::descargarAdjuntos"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-311`  
> **Flujo Origen:** `FL-FIJ-RT-GETCONSULTACOTIZACIONIND`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-311` (✅ Entregado)
* **Título de la Historia:** Descarga de Documentos Adjuntos ZIP y Vista de Pre-Diseño en Mapa OPTIMAL ROUTE en CONSULTA SISEGO (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Consultar Cotización Sisegos (`CONSULTA SISEGO`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (8 perfiles SSOT del módulo) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar desde la columna `ACCIÓN` de `CONSULTA SISEGO`: (1) la descarga en un paquete comprimido **`.zip`** de los archivos adjuntos cargados en la cotización (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)` — disponible en registros ya cotizados), y (2) la apertura de la vista cartográfica en Google Maps del simulador **`OPTIMAL ROUTE`** (`DATOS DEL PRE-DISEÑO`) con sus 8 campos superiores + botón `Buscar`, sus 4 indicadores de facilidad (`CÓDIGO FACILIDAD`, `TIPO`, `HILOS DISPONIBLES`, `UBICACIÓN DE CTO`), selector `Mapa`/`Satélite` y panel `CAPAS` con 4 capas geográficas (`SITIOS ARQUEOLÓGICOS`, `VIAS METROPOLITANAS`, `DISTRITOS RESTRICTIVOS`, `AREAS NATURALES`) (✅ Entregado)
* **Valor / Beneficio (Para):** Recuperar de forma íntegra los sustentos documentales históricos de cualquier cotización Sisego y contar con acceso referencial a la vista de pre-diseño geográfico cuando se requiera auditar facilidades o restricciones territoriales (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Los 8 perfiles TDP y el perfil EECC `TERRITORIO_INGENIERIA_CONTRATAS` del módulo.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:consulta_sisego:read` (o `fija:admin:soporte`) para TDP y `fija:eecc_consulta_sisego:read` para EECC.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` y `custom:eecc_id` (validado en servidor para usuarios EECC).
* **Comportamiento en Frontend (Angular 18+):** `btnDescargarAdjuntos` dispara la descarga `.zip` mostrando `spnDescargaZip` y `btnSimuladorOptimalRoute` despliega la vista/modal de mapa `DATOS DEL PRE-DISEÑO` (`OPTIMAL ROUTE`) con las 4 casillas de capas geográficas.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/adjuntos-zip` y `GET /api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/prediseno` protegidos con `@PreAuthorize` y validación ABAC `custom:eecc_id`. Retorna HTTP `401` (`MSG-FIJ-851`), HTTP `403` (`MSG-FIJ-852`) y HTTP `404` controlado (`MSG-FIJ-855`) cuando no existen adjuntos disponibles.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Para auditorías técnicas posteriores o revisiones históricas en `CONSULTA SISEGO`, los operadores necesitan descargar los documentos cargados durante la cotización (`PERFIL`, `SISEGO COTIZADO`, `KMZ`) empaquetados en `.zip`. Adicionalmente, el módulo expone el acceso al simulador de cotización **`OPTIMAL ROUTE`** (`DATOS DEL PRE-DISEÑO` en Google Maps), el cual presenta los metadatos del pre-diseño y capas geográficas de restricciones *(nota operativa: es una vista de pre-diseño que actualmente ya no se utiliza con frecuencia en la operación diaria, manteniéndose documentada de forma referencial para evaluación de prioridad/vigencia en la migración TO-BE)*. (✅ Entregado)
* **Paso previo en la operación:** El usuario localizó el código `CL` en la grilla de 25 columnas de `CONSULTA SISEGO` (`HU-FIJ-044`). (✅ Entregado)
* **Paso posterior en la operación:** El operador revisa localmente los archivos extraídos del `.zip` o cierra la vista de mapa retornando a `CONSULTA SISEGO` sin alterar la búsqueda vigente. (✅ Entregado)
* **Premisas de Estado:** Registro histórico existente dentro del alcance autorizado; archivos presentes en S3 para habilitar descarga `.zip`. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La consulta principal (`HU-FIJ-044`), `DETALLE COTIZACIÓN` (`HU-FIJ-309`) y `LOG COTIZACIÓN` (`HU-FIJ-310`).
  * La edición de rutas, capas geográficas o reemplazo de adjuntos. (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Controles de Descarga `.zip` y Simulador en `ACCIÓN` | [Boton maleta y globo.png](assets/Boton%20maleta%20y%20globo.png) | Corrobora los disparadores `btnDescargarAdjuntos` (descarga `.zip`) y `btnSimuladorOptimalRoute` (simulador cartográfico) dentro de los 4 botones de solo lectura de la columna `ACCIÓN` en registros cotizados/aprobados. |
| Vista Cartográfica `OPTIMAL ROUTE` — `DATOS DEL PRE-DISEÑO` | [Pre-Diseño.png](assets/Pre-Dise%C3%B1o.png) | Corrobora el título `OPTIMAL ROUTE`, sección `DATOS DEL PRE-DISEÑO` con 8 campos superiores (`ITEMPLAN:` `26-9393066012`, `PROYECTO` `SISEGOS`, `CODIGO CL:` `CL-387494`, `CLASIFICACIÓN` `ESTUDIO ESPECIAL GRIS`, `TIPO CLIENTE` `EDIFICIO MONOCLIENTE`, `SUBPROYECTO` `EMPRESAS`, `COORDENADA X:` `-76.97314206821`, `COORDENADA Y:` `-12.085095271936`), botón `Buscar`, fila inferior de 4 indicadores (`CÓDIGO FACILIDAD: MO`, `TIPO: MDF`, `HILOS DISPONIBLES: null`, `UBICACIÓN DE CTO: null`), panel `CAPAS` con 4 casillas (`SITIOS ARQUEOLÓGICOS`, `VIAS METROPOLITANAS`, `DISTRITOS RESTRICTIVOS`, `AREAS NATURALES`) y mapa Google Maps con selector `Mapa`/`Satélite` y pantalla completa. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`lbl`, `btn`, `chk`, `mdl`, `pnl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnDescargarAdjuntos` | Botón de Fila (Col. `ACCIÓN`) | Condicional | Acción de descarga documental en `.zip` (`onClick`). Visible únicamente en registros ya cotizados (oculto en `PDT COTIZACIÓN`). | Solicita empaquetado `.zip` de `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`; ante ausencia excepcional notifica `MSG-FIJ-855`. | ✅ Entregado |
| `btnSimuladorOptimalRoute` | Botón de Fila (Col. `ACCIÓN`) | No | Acción *"Simulador de Cotización"* (`onClick`). | Abre la vista cartográfica `pnlOptimalRouteMapa` (`OPTIMAL ROUTE` — `DATOS DEL PRE-DISEÑO`). *(Nota operativa: uso poco frecuente; evaluar vigencia/prioridad TO-BE).* | ✅ Entregado |
| `pnlDatosPreDiseno` | Panel Informativo (8 Campos + 4 Indicadores) | No | Cabecera **`DATOS DEL PRE-DISEÑO`** en modo solo lectura/consulta. | 8 campos superiores: `ITEMPLAN:`, `PROYECTO`, `CODIGO CL:`, `CLASIFICACIÓN`, `TIPO CLIENTE`, `SUBPROYECTO`, `COORDENADA X:`, `COORDENADA Y:`; fila inferior de 4 indicadores: `CÓDIGO FACILIDAD:`, **`TIPO:`** (ej. `MDF`), `HILOS DISPONIBLES:` (tolera `null`), `UBICACIÓN DE CTO:` (tolera `null`). | ✅ Entregado |
| `btnBuscarPreDiseno` | Botón de Consulta en Pre-Diseño | No | Rotulado **`Buscar`** debajo de los 8 campos superiores (`onClick`). | Refresca la localización/datos del pre-diseño sobre el mapa según los parámetros cargados. | ✅ Entregado |
| `chkCapaSitiosArqueologicos` / `chkCapaViasMetropolitanas` / `chkCapaDistritosRestrictivos` / `chkCapaAreasNaturales` | 4 Casillas en Panel `CAPAS` | No | Activan/desactivan superposiciones geográficas en el mapa (`onChange`). | Capas literales As-Is (To-Be con tildes): **`SITIOS ARQUEOLÓGICOS`**, **`VIAS METROPOLITANAS`** (`VÍAS METROPOLITANAS`), **`DISTRITOS RESTRICTIVOS`**, **`AREAS NATURALES`** (`ÁREAS NATURALES`). | ✅ Entregado |
| `pnlOptimalRouteMapa` | Visor Cartográfico (Google Maps) | No | Renderiza ubicación georreferenciada (`COORDENADA X`, `COORDENADA Y`), selector `Mapa`/`Satélite`, pantalla completa y capas activadas. | Solo lectura; cierre/retorno limpio hacia `CONSULTA SISEGO`. | ✅ Entregado |
| `spnDescargaZip` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback durante descarga `.zip` o carga de mapa y avisos `MSG-FIJ-855` / `MSG-FIJ-856`. | Mantiene la grilla operativa. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Dual (Solo Lectura) | Exige scope `fija:consulta_sisego:read` o `fija:eecc_consulta_sisego:read` tanto para descarga `.zip` como para vista de pre-diseño. | Seguridad / Bloqueante |
| `RN-FIJ-015` | Integridad de Empaquetado Documental `.zip` | Entrega íntegros `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)` desde S3 en un único `.zip`, emitiendo `MSG-FIJ-855` si no existen adjuntos disponibles. | Integridad |
| `RN-FIJ-017` | Aislamiento ABAC por Empresa Colaboradora | Impide a usuarios EECC descargar adjuntos o consultar pre-diseños de códigos `CL` de otra contrata (`MSG-FIJ-852`). | Seguridad / ABAC |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Error:**
  * `MSG-FIJ-851`: `"Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones."`
  * `MSG-FIJ-852`: `"Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."`
  * `MSG-FIJ-855`: `"No se encontraron archivos adjuntos disponibles para descargar en esta cotización."`
  * `MSG-FIJ-856`: `"Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de controles y mapa.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnDescargarAdjuntos` (`spnDescargaZip`):**
  * *Función Operativa:* Empaqueta y descarga en `.zip` los documentos adjuntos cargados en la cotización (`PERFIL`, `SISEGO COTIZADO`, `KMZ`).
  * *Evento / Acción Disparadora:* `onClick` valida pertenencia y existencia documental en S3 entregando descarga directa `application/zip`.
  * *Validación y Reglas Asociadas:* Emite `MSG-FIJ-855` cuando no existen adjuntos disponibles (`RN-FIJ-015`).
  * *Feedback Visual al Usuario:* Spinner breve y descarga directa del archivo `.zip`.
* **`btnSimuladorOptimalRoute` (`pnlDatosPreDiseno`, 4 `chkCapa*`, `pnlOptimalRouteMapa`):**
  * *Función Operativa:* Abre la vista de mapa `DATOS DEL PRE-DISEÑO` (`OPTIMAL ROUTE`) con los 12 campos informativos y el selector de 4 capas (`SITIOS ARQUEOLÓGICOS`, `VÍAS METROPOLITANAS`, `DISTRITOS RESTRICTIVOS`, `ÁREAS NATURALES`).
  * *Evento / Acción Disparadora:* `onClick` abre la vista; `onChange` en cada checkbox muestra u oculta su capa geográfica.
  * *Validación y Reglas Asociadas:* Solo lectura; marcado como componente de baja frecuencia operativa para evaluación de prioridad en TO-BE.
  * *Feedback Visual al Usuario:* Superposición dinámica de capas en Google Maps sin alterar datos del expediente.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Descarga directa en segundo plano para `.zip` y vista auxiliar responsiva para `OPTIMAL ROUTE` (`DATOS DEL PRE-DISEÑO`) con panel superior de 8 campos + botón `Buscar` + barra de 4 indicadores de facilidad, panel `CAPAS` con 4 checkboxes y visor cartográfico (`Mapa`/`Satélite`).
* **Manejo de Estado Reactivo:** Angular Signals para el estado de descarga y visibilidad de cada capa geográfica.
* **Flujo de Interacción:** Desde `CONSULTA SISEGO`, el usuario descarga el `.zip` con un clic o abre `OPTIMAL ROUTE` para inspeccionar el pre-diseño y activar/desactivar capas geográficas, retornando luego a la bandeja.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-311 @smoke @happy_path
Escenario: Descarga exitosa del paquete ZIP de adjuntos y apertura de vista OPTIMAL ROUTE con 4 capas
  Dado que un Gestor TDP o usuario EECC visualiza un registro cotizado en "CONSULTA SISEGO"
  Cuando pulsa "btnDescargarAdjuntos" en la columna "ACCIÓN"
  Entonces el sistema descarga un paquete ".zip" conteniendo "PERFIL", "SISEGO COTIZADO" y "RUTAS (KMZ)"
  Cuando pulsa "btnSimuladorOptimalRoute" ("Simulador de Cotización")
  Entonces se abre la vista "DATOS DEL PRE-DISEÑO" mostrando los 12 campos técnicos y los 4 selectores de capas ("SITIOS ARQUEOLÓGICOS", "VÍAS METROPOLITANAS", "DISTRITOS RESTRICTIVOS", "ÁREAS NATURALES").

@HU-FIJ-311 @negative @validation
Escenario: Notificación controlada cuando no existen archivos adjuntos disponibles para descarga ZIP
  Dado que un registro en estado inicial "PDT COTIZACIÓN" no cuenta con archivos adjuntos cargados
  Cuando el usuario pulsa "btnDescargarAdjuntos"
  Entonces el sistema mantiene la grilla activa y despliega "MSG-FIJ-855": "No se encontraron archivos adjuntos disponibles para descargar en esta cotización."

@HU-FIJ-311 @negative @business_rule
Escenario: Bloqueo de descarga ZIP o apertura de pre-diseño perteneciente a otra Empresa Colaboradora
  Dado que un usuario EECC intenta descargar adjuntos o abrir "OPTIMAL ROUTE" para un código "CL" asignado a otra contrata
  Cuando el servidor valida "custom:eecc_id"
  Entonces rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-FIJ-852".

@HU-FIJ-311 @alternative @cancel
Escenario: Cierre de la vista OPTIMAL ROUTE preservando filtros y paginación en CONSULTA SISEGO
  Dado que el usuario abrió la vista "DATOS DEL PRE-DISEÑO" y activó capas geográficas
  Cuando cierra la vista y retorna a "CONSULTA SISEGO"
  Entonces la grilla principal conserva intactos sus filtros activos sin persistir cambios.
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] El rol `Como` proviene de los perfiles oficiales SSOT del dominio.
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT para evitar duplicidades.
- [x] Evidencias visuales As-Is contrastadas y enlazadas de forma estrictamente relativa en la Sección 2.1; diseño funcional To-Be descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`lbl`, `btn`, `chk`, `mdl`, `pnl`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-311` en estado `Draft`.
