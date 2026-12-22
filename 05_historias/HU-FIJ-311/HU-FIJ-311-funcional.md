---
id: "HU-FIJ-311"
title: "Especificación Funcional: Descarga de Documentos Adjuntos ZIP y Vista de Pre-Diseño en Mapa OPTIMAL ROUTE en CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-044"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
---

# HU-FIJ-311 — Especificación Funcional: Descarga de Documentos Adjuntos ZIP y Vista de Pre-Diseño en Mapa OPTIMAL ROUTE en CONSULTA SISEGO

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `CONSULTA SISEGO` (`/getConsultaCotizacionInd`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETCONSULTACOTIZACIONIND`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-311.md](HU-FIJ-311.md) | [HU-FIJ-311-tecnica.md](HU-FIJ-311-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP — 8 perfiles SSOT de `CONSULTA SISEGO`) o Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Accionar desde la columna `ACCIÓN` de `CONSULTA SISEGO`: (1) la descarga en un paquete comprimido **`.zip`** de los documentos adjuntos cargados en la cotización (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`, disponible en expedientes ya cotizados), y (2) la apertura de la vista cartográfica **`OPTIMAL ROUTE`** (`DATOS DEL PRE-DISEÑO`) con sus 8 campos superiores + botón `Buscar`, sus 4 indicadores de facilidad (`CÓDIGO FACILIDAD`, `TIPO`, `HILOS DISPONIBLES`, `UBICACIÓN DE CTO`), selector `Mapa`/`Satélite` y panel `CAPAS` con 4 casillas geográficas (`SITIOS ARQUEOLÓGICOS`, `VÍAS METROPOLITANAS`, `DISTRITOS RESTRICTIVOS`, `ÁREAS NATURALES`),
* **Para:** Recuperar de manera íntegra los sustentos documentales históricos de cualquier cotización Sisego y consultar referencialmente la georreferenciación y capas restrictivas del pre-diseño cuando se requiera auditar un expediente.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

En la consola histórica `CONSULTA SISEGO`, las auditorías técnicas requieren recuperar en un solo clic los 3 sustentos adjuntados por la EECC durante la cotización (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`) empaquetados en `.zip`. Adicionalmente, la columna `ACCIÓN` ofrece acceso al simulador **`OPTIMAL ROUTE`** (`DATOS DEL PRE-DISEÑO`), una vista cartográfica de solo lectura con los metadatos del estudio y 4 capas de restricciones territoriales *(nota operativa: es una vista de pre-diseño de uso poco frecuente en la operación diaria, documentada referencialmente para evaluar su prioridad/vigencia en el modelo objetivo TO-BE)*.

* **Dentro del Alcance:**
  * Descarga en paquete `.zip` desde `btnDescargarAdjuntos` (visible solo en registros ya cotizados; oculto en `PDT COTIZACIÓN`) con notificación controlada `MSG-FIJ-855` ante ausencia excepcional de adjuntos.
  * Apertura de la vista cartográfica `OPTIMAL ROUTE` (`DATOS DEL PRE-DISEÑO`) desde `btnSimuladorOptimalRoute`, desplegando los 8 campos superiores, botón `Buscar`, los 4 indicadores de facilidad (tolerando valores vacíos/`null`), el mapa con selector `Mapa`/`Satélite` y pantalla completa, y el panel `CAPAS` con sus 4 casillas geográficas.
  * Control dual de acceso (8 perfiles TDP transversales + 1 perfil EECC aislado a su propia contrata).
* **Fuera del Alcance:**
  * La consulta general (`HU-FIJ-044`), `DETALLE COTIZACIÓN` (`HU-FIJ-309`) y `LOG COTIZACIÓN` (`HU-FIJ-310`).
  * La edición de rutas, capas geográficas o reemplazo de documentos adjuntos.

### 2.2 Matriz de Controles — Descarga `.zip` y Vista `OPTIMAL ROUTE` (`DATOS DEL PRE-DISEÑO`)

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `btnDescargarAdjuntos` | Botón de Fila (`ACCIÓN`) | Condicional | Descarga `.zip` (`onClick`). Visible únicamente en registros ya cotizados. | Empaqueta y descarga `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`; ante ausencia excepcional muestra `MSG-FIJ-855` (`RN-FIJ-015`). |
| `btnSimuladorOptimalRoute` | Botón de Fila (`ACCIÓN`) | No | *"Simulador de Cotización"* (`onClick`). | Abre la vista cartográfica `pnlOptimalRouteMapa` (`OPTIMAL ROUTE` — `DATOS DEL PRE-DISEÑO`). |
| `pnlDatosPreDiseno` | Panel Informativo (8 Campos + 4 Indicadores) | No | Cabecera **`DATOS DEL PRE-DISEÑO`** (solo lectura). | 8 campos superiores: `ITEMPLAN:` (`26-9393066012`), `PROYECTO` (`SISEGOS`), `CODIGO CL:` (`CL-387494`), `CLASIFICACIÓN` (`ESTUDIO ESPECIAL GRIS`), `TIPO CLIENTE` (`EDIFICIO MONOCLIENTE`), `SUBPROYECTO` (`EMPRESAS`), `COORDENADA X:` (`-76.97314206821`), `COORDENADA Y:` (`-12.085095271936`). 4 indicadores inferiores: `CÓDIGO FACILIDAD:` (`MO`), `TIPO:` (`MDF`), `HILOS DISPONIBLES:` (tolera `null`), `UBICACIÓN DE CTO:` (tolera `null`). |
| `btnBuscarPreDiseno` | Botón de Consulta | No | Rotulado **`Buscar`** (`onClick`). | Refresca la localización y los datos de pre-diseño sobre el visor cartográfico. |
| `chkCapaSitiosArqueologicos` / `chkCapaViasMetropolitanas` / `chkCapaDistritosRestrictivos` / `chkCapaAreasNaturales` | 4 Casillas en Panel `CAPAS` | No | Activan/desactivan superposiciones geográficas (`onChange`). | Capas literales (To-Be con tildes): `SITIOS ARQUEOLÓGICOS`, `VÍAS METROPOLITANAS`, `DISTRITOS RESTRICTIVOS`, `ÁREAS NATURALES`. |
| `pnlOptimalRouteMapa` | Visor Cartográfico | No | Renderiza punto georreferenciado (`X`/`Y`), selector `Mapa`/`Satélite`, pantalla completa y capas activas. | Solo lectura; el cierre retorna limpiamente a `CONSULTA SISEGO` sin perder filtros. |
| `spnDescargaZip` / `tstNotificacionAlerta` | Indicador y Alerta | No | Feedback durante descarga/carga y avisos `MSG-FIJ-855` / `MSG-FIJ-856`. | Preserva la grilla operativa. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Acceso Dual: 8 Perfiles TDP + 1 Perfil EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para `CONSULTA SISEGO` (Permiso funcional `185`), los **9 perfiles autorizados** operan exclusivamente en solo lectura:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad en Descarga `.zip` y `OPTIMAL ROUTE` |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Descarga documental `.zip` y consulta de pre-diseño cartográfico de cualquier expediente Sisego. |
| `111` | **`IMPLANTACION_SISEGOS_GESTOR`** | Implantación y Sisegos | Gestor TDP | `fija:consulta_sisego:read` | Verificación de adjuntos (`PERFIL`, `SISEGO COTIZADO`, `KMZ`) y ubicación de facilidades. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Auditoría territorial de sustentos documentales y restricciones geográficas. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Soporte operativo, descarga de expedientes `.zip` y verificación en mapa. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Revisión ejecutiva de sustentos documentales y pre-diseño. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Consulta de rutas `KMZ`, nodo `MDF` y capas restrictivas. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:consulta_sisego:read` | Soporte transversal de disponibilidad documental y pre-diseño. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría técnica integral y soporte sobre descargas y visor geográfico. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_consulta_sisego:read` | Descarga `.zip` y consulta de pre-diseño **exclusivamente sobre códigos `CL` de su propia contrata** (`RN-FIJ-017`). |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Solo Lectura (`RN-GLO-001`):** Ningún actor puede reemplazar adjuntos ni alterar rutas o capas cartográficas desde `CONSULTA SISEGO`.
* **Aislamiento por Contrata (`RN-FIJ-017`):** Los usuarios EECC reciben `MSG-FIJ-852` si intentan descargar adjuntos o consultar el pre-diseño de un código `CL` asignado a otra contrata.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Dual (Solo Lectura) | Exige sesión vigente (`MSG-FIJ-851`) y scope autorizado para descarga `.zip` y apertura de `OPTIMAL ROUTE`. | Seguridad / Bloqueante |
| `RN-FIJ-015` | Integridad de Empaquetado Documental `.zip` | Entrega íntegros `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)` en un único `.zip`; si no existen adjuntos notifica `MSG-FIJ-855`. | Integridad |
| `RN-FIJ-017` | Aislamiento ABAC por Empresa Colaboradora | Impide a usuarios EECC descargar adjuntos o consultar pre-diseños de códigos `CL` pertenecientes a otra contrata (`MSG-FIJ-852`). | Seguridad / ABAC |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-851` | Seguridad | `"Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones."` | Sesión expirada al solicitar descarga o apertura de mapa. |
| `MSG-FIJ-852` | Seguridad | `"Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."` | Perfil sin permiso o acceso cruzado de EECC. |
| `MSG-FIJ-855` | Informativo | `"No se encontraron archivos adjuntos disponibles para descargar en esta cotización."` | Solicitud de descarga `.zip` cuando el código `CL` no posee adjuntos disponibles. |
| `MSG-FIJ-856` | Error Técnico | `"Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."` | Fallo de comunicación durante la descarga `.zip` o carga del pre-diseño. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Validación de Acceso Dual en Columna ACCIÓN"]
        A(["🟢 Inicio: Usuario selecciona acción en fila de CONSULTA SISEGO"]) --> B{"¿Sesión activa y scope autorizado?"}
        B -- "No" --> C["🔴 Bloqueo: MSG-FIJ-851 / MSG-FIJ-852"]
        B -- "Sí" --> D{"¿Usuario EECC sobre código CL de otra contrata?"}
        D -- "Sí" --> E["🔴 Bloqueo ABAC: MSG-FIJ-852"]
        D -- "No" --> F{"¿Acción elegida?"}
    end

    subgraph S2 ["2. Descarga Documental .zip o Vista Cartográfica OPTIMAL ROUTE"]
        F -- "Descargar Documentos (.zip)" --> G{"¿Existen adjuntos cargados?"}
        G -- "No" --> H["Mantener grilla y mostrar MSG-FIJ-855"]
        G -- "Sí" --> I["Descargar paquete .zip (PERFIL, SISEGO COTIZADO, RUTAS KMZ)"]
        F -- "Simulador OPTIMAL ROUTE" --> J["Abrir vista DATOS DEL PRE-DISEÑO (8 campos + Buscar + 4 indicadores + Mapa/Satélite)"]
        J --> K["Activar o desactivar 4 casillas en panel CAPAS (solo lectura)"]
        K --> L["Cerrar vista y retornar a CONSULTA SISEGO sin pérdida de filtros"]
    end

    C --> M(["🔴 Fin: Acceso Denegado"])
    E --> M
    H --> N(["🔴 Fin: Retorno a Grilla HU-FIJ-044"])
    I --> N
    L --> N
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Descarga `.zip` en Segundo Plano:** Al accionar `btnDescargarAdjuntos`, muestra `spnDescargaZip` e inicia la descarga directa del archivo `.zip`; si no hay archivos disponibles despliega `MSG-FIJ-855` sin interrumpir la tabla.
* **Vista Cartográfica `OPTIMAL ROUTE`:** Encabezado `DATOS DEL PRE-DISEÑO` con 8 campos informativos, botón `Buscar`, barra inferior de 4 indicadores (`CÓDIGO FACILIDAD`, `TIPO`, `HILOS DISPONIBLES`, `UBICACIÓN DE CTO`), panel `CAPAS` con 4 checkboxes (`SITIOS ARQUEOLÓGICOS`, `VÍAS METROPOLITANAS`, `DISTRITOS RESTRICTIVOS`, `ÁREAS NATURALES`) y mapa interactivo (`Mapa`/`Satélite`, pantalla completa).
* **Retorno Limpio:** Cerrar la vista cartográfica devuelve al usuario a `CONSULTA SISEGO` preservando los 10 filtros y la página vigente.

---

## 7. Escenarios Operativos de Referencia

1. **Recuperación de Sustentos Históricos:** Un Gestor TDP consulta `CL-387494` en estado `APROBADO`, acciona `btnDescargarAdjuntos` y descarga el archivo `.zip` conteniendo `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`.
2. **Inspección de Capas Restrictivas en `OPTIMAL ROUTE`:** El operador abre `btnSimuladorOptimalRoute`, verifica `ITEMPLAN: 26-9393066012`, `CÓDIGO FACILIDAD: MO`, `TIPO: MDF` y activa las casillas `SITIOS ARQUEOLÓGICOS` y `VÍAS METROPOLITANAS` sobre el mapa para verificar restricciones antes de cerrar y volver a la bandeja.
3. **Ausencia de Adjuntos / Bloqueo Cruzado EECC:** Si se invoca la descarga sobre un expediente sin archivos, recibe `MSG-FIJ-855`; si un usuario EECC intenta descargar adjuntos de otra contrata, recibe `MSG-FIJ-852`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-311 @cotizacion @consulta_sisego
Característica: Descarga de Documentos Adjuntos ZIP y Vista de Pre-Diseño en Mapa OPTIMAL ROUTE
  Como Gestor TDP o Empresa Colaboradora (EECC) autorizada en CONSULTA SISEGO
  Quiero descargar el paquete ZIP de adjuntos y consultar la vista cartográfica OPTIMAL ROUTE
  Para recuperar los sustentos históricos y revisar referencialmente el pre-diseño y capas territoriales

  @smoke @happy_path
  Escenario: Descarga exitosa del paquete ZIP de adjuntos y apertura de vista OPTIMAL ROUTE con 4 capas
    Dado que un Gestor TDP o usuario EECC visualiza un registro cotizado en "CONSULTA SISEGO"
    Cuando pulsa "btnDescargarAdjuntos" en la columna "ACCIÓN"
    Entonces el sistema descarga un paquete ".zip" conteniendo "PERFIL", "SISEGO COTIZADO" y "RUTAS (KMZ)"
    Cuando pulsa "btnSimuladorOptimalRoute" ("Simulador de Cotización")
    Entonces se abre la vista "DATOS DEL PRE-DISEÑO" mostrando los 8 campos superiores, los 4 indicadores de facilidad y los 4 selectores de capas ("SITIOS ARQUEOLÓGICOS", "VÍAS METROPOLITANAS", "DISTRITOS RESTRICTIVOS", "ÁREAS NATURALES").

  @negative @validation
  Escenario: Notificación controlada cuando no existen archivos adjuntos disponibles para descarga ZIP
    Dado que un registro no cuenta con archivos adjuntos cargados
    Cuando el usuario intenta accionar "btnDescargarAdjuntos"
    Entonces el sistema mantiene la grilla activa y despliega "MSG-FIJ-855": "No se encontraron archivos adjuntos disponibles para descargar en esta cotización."

  @negative @business_rule
  Escenario: Bloqueo de descarga ZIP o apertura de pre-diseño perteneciente a otra Empresa Colaboradora
    Dado que un usuario EECC intenta descargar adjuntos o abrir "OPTIMAL ROUTE" para un código "CL" asignado a otra contrata
    Cuando el servicio valida "custom:eecc_id"
    Entonces rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-FIJ-852".

  @alternative @cancel
  Escenario: Cierre de la vista OPTIMAL ROUTE preservando filtros y paginación en CONSULTA SISEGO
    Dado que el usuario abrió la vista "DATOS DEL PRE-DISEÑO" y activó capas geográficas
    Cuando cierra la vista y retorna a "CONSULTA SISEGO"
    Entonces la grilla principal conserva intactos sus filtros activos sin persistir cambios.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Controles de Descarga `.zip` y Simulador en Columna `ACCIÓN`
![Controles de Descarga ZIP y Simulador OPTIMAL ROUTE](assets/Boton%20maleta%20y%20globo.png)

### 9.2 Vista Cartográfica `OPTIMAL ROUTE` — `DATOS DEL PRE-DISEÑO` y Panel `CAPAS`
![Vista Cartográfica OPTIMAL ROUTE y DATOS DEL PRE-DISEÑO](assets/Pre-Dise%C3%B1o.png)

* **Hallazgos Corroborados:** Presencia de ambos disparadores de solo lectura en `ACCIÓN`, cabecera `DATOS DEL PRE-DISEÑO` con 8 campos + botón `Buscar`, fila inferior de 4 indicadores (`CÓDIGO FACILIDAD`, `TIPO`, `HILOS DISPONIBLES`, `UBICACIÓN DE CTO`), panel `CAPAS` con 4 casillas y visor Google Maps (`Mapa`/`Satélite`).

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación OAuth2 / RBAC) y `HU-FIJ-044` (Grilla principal de 25 columnas de `CONSULTA SISEGO`).
* **Historias Relacionadas:** `HU-FIJ-034` (Carga inicial de `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`), `HU-FIJ-309` (`DETALLE COTIZACIÓN`), `HU-FIJ-310` (`LOG COTIZACIÓN`).
* **Flujo Origen:** [sisegos-consultar_cotizacion.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso dual (8 perfiles TDP + 1 perfil EECC con aislamiento `RN-FIJ-017`) documentado con Matriz SoD.
- [x] Descarga `.zip` (`RN-FIJ-015` / `MSG-FIJ-855`) y vista `OPTIMAL ROUTE` (`DATOS DEL PRE-DISEÑO` + 4 capas) contrastados con las 2 evidencias visuales reales.
- [x] Cero referencias a almacenamiento físico, tablas técnicas, colores de UI o rutas absolutas.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional `HU-FIJ-311` basada en `HU-FIJ-311-input.md`, flujo `FL-FIJ-RT-GETCONSULTACOTIZACIONIND` y las 2 evidencias visuales corroboradas. |
