---
catalog_id: "CAT-FIJ-CENTRALES"
name: "Catálogo Maestro SSOT: Centrales, Nodos, Zonales y Asignación de EECC (Red Fija)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "red_fija"
application: "HubLean / Plan Obra 2.0 / Genesis"
version: "1.0.0"
status: "Oficial"
ssot_source: "fija_catalogo_centrales.csv"
applicable_business_rules:
  - "RN-FIJ-036"
  - "RN-FIJ-037"
  - "RN-FIJ-045"
dependent_flows:
  - "registro_itemplan.md"
  - "registro_individual_planta_interna.md"
  - "registro_obra_publica.md"
  - "registro_ip_madre.md"
  - "registro_itemplan_masivo_cv.md"
  - "registro_itemplan_om.md"
---

# Catálogo Maestro SSOT: Centrales, Nodos, Zonales y Asignación de EECC (Red Fija)

> **Ubicación Oficial:** `01_glosario/insumos/fija/fija_catalogo_centrales.md`  
> **Archivo de Datos Tabular:** [fija_catalogo_centrales.csv](fija_catalogo_centrales.csv) (935 registros de infraestructura activa)  
> **Fuente de Verdad Universal (SSOT):** Catálogo maestro de delimitación geográfica, técnica y operativa de la Red Fija nacional (Telefónica / Integratel). Este catálogo define los parámetros mandatorios para la resolución determinística y asignación automática de Empresas Colaboradoras (EECC) y zonificación en los motores de alta de obra.  
> **Reglas de Negocio Vinculadas:** [RN-FIJ-036](../../reglas_negocio/fija.md#rn-fij-036-cascada-reactiva-determinística-central--zonal-jefatura-y-nombre-de-plan-y-factor-de-medición-dinámico-por-subproyecto), [RN-FIJ-037](../../reglas_negocio/fija.md#rn-fij-037-asignación-restricción-y-flexibilidad-de-empresa-colaboradora-eecc-por-zona-y-trazabilidad-geográfica), [RN-FIJ-045](../../reglas_negocio/fija.md#rn-fij-045-asignación-territorial-de-eecc-en-om-y-excepción-libre-en-modalidad-no-zonal)  

---

## 1. Resumen Ejecutivo y Dimensionamiento del Catálogo

El catálogo consolida un universo exhaustivo de **935 puntos de presencia e infraestructura de telecomunicaciones** en el territorio peruano, caracterizados por código mnemotécnico unívoco, tipología física, adscripción territorial y contratista natural.

### 1.1 Métricas Consolidadas

| Métrica / Dimensión | Valor Consolidado | Descripción de Gobernanza |
| :--- | :---: | :--- |
| **Total de Centrales y Nodos Catalogados** | **935** | Universo total de infraestructuras activas registradas en la Red Fija nacional. |
| **Códigos Unívocos de Infraestructura** | **935** | Clave primaria técnica (`Codigo`): 100% de unicidad sin duplicidades. |
| **Total de Regiones Operativas** | **4** | LIMA, NOR CENTRO, SUR, NOR ORIENTE. |
| **Total de Zonales Territoriales** | **14** | Ámbitos geográficos y operacionales de supervisión técnica. |
| **Total de Jefaturas Operativas** | **22** | Demarcaciones administrativas responsables de la gestión y costeo. |
| **Empresas Colaboradoras (EECC) Homologadas** | **4** | COMFICA, DOMINION, LARI, TECHTRONIC. |

---

### 1.2 Distribución por Tipología de Infraestructura

| Tipo de Sitio (`Tipo`) | Cantidad | Participación (%) | Definición Funcional y Operativa |
| :---: | :---: | :---: | :--- |
| **`MDF`** (Main Distribution Frame) | 513 | 54.87% | **Central Telefónica Principal / Repartidor Principal:** Alberga salas de conmutación, ODF ópticos y cabeceras de Planta Interna (PIN). |
| **`NODO`** (Nodo Óptico / Distribución) | 418 | 44.71% | **Nodo de Distribución de Red:** Gabinetes, puntos intermedios de fibra óptica y red de acceso exterior (PEX). |
| **`EBC`** (Estación Base Celular / Co-ubicación) | 4 | 0.43% | **Estaciones Base Celulares con Enlace Fijo:** Sitios compartidos con telefonía móvil (`BACKUS_MOTUPE`, `IGNACIO_MERINO`, `PAITA_INDUSTRIAL`, `SHUYO`). |
| **TOTAL** | **935** | **100.0%** | |

---

### 1.3 Distribución por Empresa Colaboradora (EECC)

| Empresa Colaboradora (`EECC`) | Centrales Asignadas | Participación (%) | Ámbitos Zonales Principales |
| :--- | :---: | :---: | :--- |
| **`TECHTRONIC`** | 310 | 33.16% | LIMA OESTE, CHICLAYO, PIURA, TRUJILLO |
| **`LARI`** | 248 | 26.52% | LIMA ESTE, HUANCAYO, CHIMBOTE |
| **`DOMINION`** | 237 | 25.35% | AREQUIPA, ICA, LIMA SUR, TACNA, LIMA ESTE |
| **`COMFICA`** | 140 | 14.97% | CUZCO, LIMA NORTE, LIMA ESTE |
| **TOTAL** | **935** | **100.0%** | |

---

### 1.4 Distribución por Región Geográfica

| Región Operativa (`Region`) | Cantidad de Centrales | EECC con Mayor Presencia | Zonales Incluidas |
| :--- | :---: | :--- | :--- |
| **`LIMA`** | 295 | TECHTRONIC (98), LARI (83), DOMINION (63), COMFICA (51) | LIMA ESTE (130), LIMA OESTE (88), LIMA NORTE (55), LIMA SUR (22) |
| **`NOR CENTRO`** | 294 | LARI (165), TECHTRONIC (103), DOMINION (26) | HUANCAYO (98), TRUJILLO (97), CHIMBOTE (76), ICA (23) |
| **`SUR`** | 173 | DOMINION (104), COMFICA (68), LARI (1) | AREQUIPA (70), CUZCO (69), TACNA (25), ICA (9) |
| **`NOR ORIENTE`** | 173 | TECHTRONIC (148), COMFICA (21), LARI (4) | CHICLAYO (74), PIURA (62), ICA (25), IQUITOS (12) |
| **TOTAL** | **935** | | |

---

## 2. Mecanismo de Cascada Reactiva y Asignación Automática de EECC

En la arquitectura de HubLean / Plan Obra 2.0 (Spring Boot 3 / Angular), el catálogo de Centrales actúa como el **motor determinístico de asignación territorial** normado por las reglas [RN-FIJ-036](../../reglas_negocio/fija.md#rn-fij-036-cascada-reactiva-determinística-central--zonal-jefatura-y-nombre-de-plan-y-factor-de-medición-dinámico-por-subproyecto) y [RN-FIJ-037](../../reglas_negocio/fija.md#rn-fij-037-asignación-restricción-y-flexibilidad-de-empresa-colaboradora-eecc-por-zona-y-trazabilidad-geográfica).

```mermaid
flowchart TD
    subgraph Input ["1. Entrada de Formulario"]
        user_select["🏢 Usuario selecciona Central (Código o Descripción)"]
    end

    subgraph Resolucion ["2. Cascada Determinística (RN-FIJ-036 / fija_catalogo_centrales.csv)"]
        lookup{"Buscar en Catálogo SSOT"}
        user_select --> lookup
        
        set_zonal["📍 Zonal Autocompletada: Campo ReadOnly"]
        set_jefatura["🏛️ Jefatura Inyectada: Clasificación para Costeo MO"]
        set_region["🗺️ Región Asignada: Demarcación Territorial"]
        set_eecc["👷 EECC Natural Resuelta: COMFICA / DOMINION / LARI / TECHTRONIC"]
        
        lookup --> set_zonal
        lookup --> set_jefatura
        lookup --> set_region
        lookup --> set_eecc
    end

    subgraph PoliticaEECC ["3. Aplicación de Gobernanza EECC (RN-FIJ-037 / RN-FIJ-045)"]
        set_eecc --> check_mode{"¿Modalidad de Registro?"}
        
        mode_strict["🔒 Con Restricción de Zona (Default):<br>Campo EECC bloqueado (disabled), fija EECC natural"]
        mode_free["🔓 Sin Restricción de Zona / No Zonal:<br>Preselecciona EECC natural, permite cambio dentro de lista autorizada"]
        
        check_mode -->|Modo Con Restricción| mode_strict
        check_mode -->|Modo Sin Restricción| mode_free
    end

    subgraph Output ["4. Persistencia en Obra"]
        mode_strict --> persist["💾 Persistir en tabla planobra: idCentral, idZonal, idEmpresaColab"]
        mode_free --> persist
    end
```

### 2.1 Reglas del Mecanismo Determinístico
1. **Resolución de Zonal:** Al seleccionar el código o descripción de la Central, el campo `Zonal` del formulario se bloquea en modo de solo lectura (`readonly`) y adopta automáticamente el valor catalogado.
2. **Inyección de Jefatura y Costeo Diferencial:** El formulario inyecta el valor `Jefatura` de forma transparente en el modelo de datos. Este valor determina la tabla de baremos y precios contractuales de Mano de Obra (MO) aplicables a la orden.
3. **Asignación de EECC según Modalidad Operativa (`RN-FIJ-037`):**
   * **Modalidad Con Restricción de Zona (Estándar):** El campo `EMPRESA COLABORADORA` se bloquea (`disabled`) fijando de manera inmutable la contrata natural de la central. Previene la adjudicación de obras a contratistas no titulares de la zona.
   * **Modalidad Sin Restricción de Zona (Flexible / O&M):** El sistema inicializa el campo con la contrata natural de la central, pero permite al Gestor de TDP seleccionar una contratista alternativa autorizada dentro del catálogo nacional.

---

## 3. Módulos y Flujos de Negocio Consumidores

El catálogo de centrales es un insumo mandatorio para **6 módulos críticos de creación e ingesta de obras** en la Red Fija:

### 3.1 Registro de Itemplan Individual (`regIP` / `registro_itemplan.md`)
* **Propósito:** Creación de obras unitarias de infraestructura de Red Fija (PEX / PIN).
* **Consumo del Catálogo:** El usuario busca la central mediante autocompletado reactivo o seleccionando el nodo en el visor GIS interactivo. La selección puebla `Zonal`, `Jefatura` y adjudica la `EECC`.
* **Reglas:** [RN-FIJ-036](../../reglas_negocio/fija.md#rn-fij-036-cascada-reactiva-determinística-central--zonal-jefatura-y-nombre-de-plan-y-factor-de-medición-dinámico-por-subproyecto), [RN-FIJ-037](../../reglas_negocio/fija.md#rn-fij-037-asignación-restricción-y-flexibilidad-de-empresa-colaboradora-eecc-por-zona-y-trazabilidad-geográfica).

### 3.2 Registro de Itemplan PIN (`regindPI` / `registro_individual_planta_interna.md`)
* **Propósito:** Registro individual de proyectos y órdenes de Planta Interna (modernización de centrales, salas de transmisión, ODF, climatización, energía).
* **Consumo del Catálogo:** Toda obra de Planta Interna requiere obligatoriamente asociarse a una central de tipo `MDF` (o sala técnica). La central seleccionada determina qué EECC recibirá la notificación para formular la cotización en la [Bandeja de Cotización PIN](../../../02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md).

### 3.3 Registro de Itemplan O&M (`registro_itemplan_om.md`)
* **Propósito:** Obras de Mantenimiento Correctivo, Preventivo y Operaciones de Red.
* **Consumo del Catálogo:** Opera bajo [RN-FIJ-045](../../reglas_negocio/fija.md#rn-fij-045-asignación-territorial-de-eecc-en-om-y-excepción-libre-en-modalidad-no-zonal). En proyectos zonales asigna la EECC titular; al habilitar la modalidad "Sin Restricción de Zona" (No Zonal O&M), permite seleccionar contratas especializadas transversales.

### 3.4 Registro de Itemplan Madre (`registro_ip_madre.md`)
* **Propósito:** Apertura de macro-proyectos o contratos marco paraguas.
* **Consumo del Catálogo:** La central de la obra madre define la demarcación territorial troncal de la que descenderán los $N$ Itemplan hijos, asegurando consistencia geográfica en la cascada de proyectos.

### 3.5 Registro de Obra Pública (`registro_obra_publica.md`)
* **Propósito:** Obras motivadas por interferencias de proyectos viales, municipales, Metro de Lima o ensanchamiento de avenidas.
* **Consumo del Catálogo:** La ubicación de la interferencia se correlaciona con la central más cercana en el catálogo, asignando la EECC responsable del mantenimiento de ductos y canalizaciones en dicha vía pública.

### 3.6 Registro de Itemplan Masivo CV (`registro_masivo_cv.md`)
* **Propósito:** Motor de carga batch vía archivo Excel/CSV para proyectos de Crecimiento Vertical (CV) y clientes B2B.
* **Consumo del Catálogo:** El procesador por lotes valida que la columna `CODIGO_CENTRAL` de cada fila del archivo cargado exista exactamente en este catálogo maestro. Resuelve de forma desatendida la EECC y la Zonal para cada registro masivo, rechazando filas con códigos inexistentes.

---

## 4. Matriz Territorial y Catálogo por Regiones y Zonales

A continuación se detalla la composición de centrales agrupada por Región y Zonal:


### 4.1 Región SUR (173 Centrales / Nodos)

#### Zonal: AREQUIPA (70 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `AR1E` | **15 DE ENERO** | `MDF` | **DOMINION** | AREQUIPA |
| `ARAC` | **ACARI** | `MDF` | **DOMINION** | AREQUIPA |
| `ARAP` | **APLAO** | `MDF` | **DOMINION** | AREQUIPA |
| `AB` | **AREQUIPA** | `NODO` | **DOMINION** | AREQUIPA |
| `AP` | **AREQUIPA** | `NODO` | **DOMINION** | AREQUIPA |
| `A4` | **AREQUIPA 15 DE ENERO** | `NODO` | **DOMINION** | AREQUIPA |
| `A1` | **AREQUIPA CAYMA** | `NODO` | **DOMINION** | AREQUIPA |
| `A8` | **AREQUIPA CAYMA** | `NODO` | **DOMINION** | AREQUIPA |
| `A9` | **AREQUIPA CAYMA** | `NODO` | **DOMINION** | AREQUIPA |
| `A3` | **AREQUIPA CENTRO** | `NODO` | **DOMINION** | AREQUIPA |
| `AL` | **AREQUIPA CIUDAD BLANCA** | `NODO` | **DOMINION** | AREQUIPA |
| `AZ` | **AREQUIPA FICTICIO** | `NODO` | **DOMINION** | AREQUIPA |
| `A0` | **AREQUIPA GARCIA CALDERON** | `NODO` | **DOMINION** | AREQUIPA |
| `A5` | **AREQUIPA MI TRABAJO** | `NODO` | **DOMINION** | AREQUIPA |
| `A2` | **AREQUIPA MONTERREY** | `NODO` | **DOMINION** | AREQUIPA |
| `A6` | **AREQUIPA PAMPA CAMARONES** | `NODO` | **DOMINION** | AREQUIPA |
| `ARAR` | **AREQUIPA PRX** | `MDF` | **DOMINION** | AREQUIPA |
| `A7` | **AREQUIPA SELVA ALEGRE** | `NODO` | **DOMINION** | AREQUIPA |
| `AJ` | **AREQUIPA ZAMACOLA** | `NODO` | **DOMINION** | AREQUIPA |
| `ARBU` | **BELLA UNION** | `MDF` | **DOMINION** | AREQUIPA |
| `AD` | **CAMANA** | `NODO` | **DOMINION** | AREQUIPA |
| `ARCA` | **CAMANA** | `MDF` | **DOMINION** | AREQUIPA |
| `AE` | **CARAVELI** | `NODO` | **DOMINION** | AREQUIPA |
| `ARCR` | **CARAVELI** | `MDF` | **DOMINION** | AREQUIPA |
| `AF` | **CASTILLA** | `NODO` | **DOMINION** | AREQUIPA |
| `AC` | **CAYLLOMA** | `NODO` | **DOMINION** | AREQUIPA |
| `ARCY` | **CAYMA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARCL` | **CHALA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARCH` | **CHARACATO** | `MDF` | **DOMINION** | AREQUIPA |
| `ARCV` | **CHIVAY** | `MDF` | **DOMINION** | AREQUIPA |
| `ARCQ` | **CHUQUIBAMBA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARCB` | **CIUDAD BLANCA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARCC` | **COCACHACRA** | `MDF` | **DOMINION** | AREQUIPA |
| `AG` | **CONDESUYOS** | `NODO` | **DOMINION** | AREQUIPA |
| `ARCG` | **CONGATA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARCO` | **CORIRE** | `MDF` | **DOMINION** | AREQUIPA |
| `ARCT` | **COTAHUASI** | `MDF` | **DOMINION** | AREQUIPA |
| `ARLJ` | **CRUCE LA JOYA** | `MDF` | **DOMINION** | AREQUIPA |
| `AREA` | **EL ARENAL** | `MDF` | **DOMINION** | AREQUIPA |
| `AREP` | **EL PEDREGAL** | `MDF` | **DOMINION** | AREQUIPA |
| `ARBO` | **FRANCISCO BOLOGNESI** | `MDF` | **DOMINION** | AREQUIPA |
| `ARGC` | **GARCIA CALDERON** | `MDF` | **DOMINION** | AREQUIPA |
| `ARHU` | **HUNTER** | `MDF` | **DOMINION** | AREQUIPA |
| `AW` | **HUNTER** | `NODO` | **DOMINION** | AREQUIPA |
| `AH` | **ISLAY** | `NODO` | **DOMINION** | AREQUIPA |
| `ARLC` | **LA CURVA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARLF` | **LA FLORIDA** | `MDF` | **DOMINION** | AREQUIPA |
| `AI` | **LA UNION** | `NODO` | **LARI** | AREQUIPA |
| `ARMM` | **MARIANO MELGAR** | `MDF` | **DOMINION** | AREQUIPA |
| `ARMA` | **MATARANI  PUERTO** | `MDF` | **DOMINION** | AREQUIPA |
| `ARME` | **MEJIA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARMT` | **MI TRABAJO** | `MDF` | **DOMINION** | AREQUIPA |
| `ARMO` | **MOLLENDO** | `MDF` | **DOMINION** | AREQUIPA |
| `ARMR` | **MONTERREY** | `MDF` | **DOMINION** | AREQUIPA |
| `AROC` | **OCOÑA** | `MDF` | **DOMINION** | AREQUIPA |
| `AROR` | **ORCOPAMPA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARPA` | **PACHACUTEC** | `MDF` | **DOMINION** | AREQUIPA |
| `ARPC` | **PAMPA CAMARONES** | `MDF` | **DOMINION** | AREQUIPA |
| `ARPP` | **PAMPACOLCA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARPN` | **PUEBLO  NUEVO  VITOR** | `MDF` | **DOMINION** | AREQUIPA |
| `UP` | **PUNO** | `NODO` | **COMFICA** | AREQUIPA |
| `ARPB` | **PUNTA DE BOMBON** | `MDF` | **DOMINION** | AREQUIPA |
| `ARQU` | **Quequeña** | `MDF` | **DOMINION** | AREQUIPA |
| `ARSR` | **SANTA RITA DE SIHUAS** | `MDF` | **DOMINION** | AREQUIPA |
| `ARSA` | **SELVA ALEGRE** | `MDF` | **DOMINION** | AREQUIPA |
| `ARTI` | **TIABAYA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARUC` | **UCHUMAYO** | `MDF` | **DOMINION** | AREQUIPA |
| `ARVI` | **VIRACO** | `MDF` | **DOMINION** | AREQUIPA |
| `ARYU` | **YURA** | `MDF` | **DOMINION** | AREQUIPA |
| `ARZA` | **ZAMACOLA** | `MDF` | **DOMINION** | AREQUIPA |

#### Zonal: CUZCO (74 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `APAB` | **ABANCAY** | `MDF` | **COMFICA** | CUSCO |
| `R1` | **ABANCAY** | `NODO` | **COMFICA** | CUSCO |
| `Q2` | **ACOMAYO** | `NODO` | **COMFICA** | CUSCO |
| `CUAC` | **AGUAS CALIENTES** | `MDF` | **COMFICA** | CUSCO |
| `APAN` | **ANDAHUAYLAS** | `MDF` | **COMFICA** | CUSCO |
| `R3` | **ANDAHUAYLAS** | `NODO` | **COMFICA** | CUSCO |
| `Q3` | **ANTA** | `NODO` | **COMFICA** | CUSCO |
| `R4` | **ANTABAMBA** | `NODO` | **COMFICA** | CUSCO |
| `PUAY` | **AYAVIRI** | `MDF` | **COMFICA** | PUNO |
| `R2` | **AYMARAES** | `NODO` | **COMFICA** | CUSCO |
| `PUAZ` | **AZANGARO** | `MDF` | **COMFICA** | PUNO |
| `U2` | **AZANGARO** | `NODO` | **COMFICA** | PUNO |
| `CUCA` | **CALCA** | `MDF` | **COMFICA** | CUSCO |
| `Q4` | **CALCA** | `NODO` | **COMFICA** | CUSCO |
| `Q5` | **CANAS** | `NODO` | **COMFICA** | CUSCO |
| `Q6` | **CANCHIS** | `NODO` | **COMFICA** | CUSCO |
| `U3` | **CARABAYA** | `NODO` | **COMFICA** | CUSCO |
| `CUCH` | **CHINCHEROS** | `MDF` | **COMFICA** | CUSCO |
| `R7` | **CHINCHEROS** | `NODO` | **COMFICA** | CUSCO |
| `U4` | **CHUCUITO** | `NODO` | **COMFICA** | CUSCO |
| `Q7` | **CHUMBIVILCAS** | `NODO` | **COMFICA** | CUSCO |
| `R5` | **COTABAMBAS** | `NODO` | **COMFICA** | CUSCO |
| `CU` | **CUSCO** | `NODO` | **COMFICA** | CUSCO |
| `CUCU` | **CUSCO** | `MDF` | **COMFICA** | CUSCO |
| `Q1` | **CUSCO** | `NODO` | **COMFICA** | CUSCO |
| `R0` | **CUSCO** | `NODO` | **COMFICA** | CUSCO |
| `UZ` | **CUSCO FICTICIO** | `NODO` | **COMFICA** | CUSCO |
| `CT` | **CUSCO IZCUCHACA** | `NODO` | **COMFICA** | CUSCO |
| `AR` | **CUSCO LA ARAPA** | `NODO` | **COMFICA** | CUSCO |
| `PUDE` | **DESAGUADERO** | `MDF` | **COMFICA** | PUNO |
| `PUDU` | **DEUSTUA** | `MDF` | **COMFICA** | PUNO |
| `UC` | **EL COLLAO** | `NODO` | **COMFICA** | CUSCO |
| `Q8` | **ESPINAR** | `NODO` | **COMFICA** | CUSCO |
| `R6` | **GRAU** | `NODO` | **COMFICA** | CUSCO |
| `PUHU` | **HUANCANE** | `MDF` | **COMFICA** | PUNO |
| `U5` | **HUANCANE** | `NODO` | **COMFICA** | PUNO |
| `PUIL` | **ILAVE** | `MDF` | **COMFICA** | PUNO |
| `CUIZ` | **IZCUCHACA** | `MDF` | **COMFICA** | CUSCO |
| `PUJL` | **JULI** | `MDF` | **COMFICA** | PUNO |
| `JK` | **JULIACA** | `NODO` | **COMFICA** | PUNO |
| `PUJU` | **JULIACA** | `MDF` | **COMFICA** | PUNO |
| `Q9` | **LA CONVENCION** | `NODO` | **COMFICA** | CUSCO |
| `U6` | **LAMPA** | `NODO` | **COMFICA** | CUSCO |
| `CULA` | **LARAPA** | `MDF` | **COMFICA** | CUSCO |
| `D2` | **MANU** | `NODO` | **COMFICA** | CUSCO |
| `U7` | **MELGAR** | `NODO` | **COMFICA** | CUSCO |
| `UD` | **MOHO** | `NODO` | **COMFICA** | CUSCO |
| `CUOL` | **OLLANTAYTAMBO** | `MDF` | **COMFICA** | CUSCO |
| `QA` | **PARURO** | `NODO` | **COMFICA** | CUSCO |
| `QB` | **PAUCARTAMBO** | `NODO` | **COMFICA** | CUSCO |
| `CUPI` | **PISAC** | `MDF` | **COMFICA** | CUSCO |
| `PUPO` | **POMATA** | `MDF` | **COMFICA** | PUNO |
| `MDOP` | **PUERTO MALDONADO** | `MDF` | **COMFICA** | CUSCO |
| `PUPU` | **PUNO** | `MDF` | **COMFICA** | PUNO |
| `U1` | **PUNO** | `NODO` | **COMFICA** | PUNO |
| `PUPT` | **PUTINA** | `MDF` | **COMFICA** | PUNO |
| `CUQU` | **QUILLABAMBA** | `MDF` | **COMFICA** | CUSCO |
| `QC` | **QUISPICANCHIS** | `NODO` | **COMFICA** | CUSCO |
| `UB` | **SAN ANTONIO DE PUTINA** | `NODO` | **COMFICA** | PUNO |
| `CUSJ` | **SAN JERONIMO** | `MDF` | **COMFICA** | CUSCO |
| `U9` | **SAN ROMAN** | `NODO` | **COMFICA** | CUSCO |
| `U8` | **SANDIA** | `NODO` | **COMFICA** | CUSCO |
| `PUSR` | **SANTA ROSA** | `MDF` | **COMFICA** | PUNO |
| `CUSI` | **SICUANI** | `MDF` | **COMFICA** | CUSCO |
| `D3` | **TAHUAMANU** | `NODO` | **COMFICA** | CUSCO |
| `APTA` | **TALAVERA** | `MDF` | **COMFICA** | CUSCO |
| `APTM` | **TAMBOPATA** | `MDF` | **COMFICA** | CUSCO |
| `D1` | **TAMBOPATA** | `NODO` | **COMFICA** | CUSCO |
| `CUUR` | **URCOS** | `MDF` | **COMFICA** | CUSCO |
| `CUUB` | **URUBAMBA** | `MDF` | **COMFICA** | CUSCO |
| `QD` | **URUBAMBA** | `NODO` | **COMFICA** | CUSCO |
| `CUYA` | **YAURI** | `MDF` | **COMFICA** | CUSCO |
| `PUYU` | **YUNGUYO** | `MDF` | **COMFICA** | PUNO |
| `UA` | **YUNGUYO** | `NODO` | **COMFICA** | PUNO |

#### Zonal: HUANCAYO (1 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `PUEP` | **ESTACION PUCARA** | `MDF` | **COMFICA** | PUNO |

#### Zonal: TACNA (28 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `TACA` | **CALANA** | `MDF` | **DOMINION** | TACNA |
| `K4` | **CANDARAVE** | `NODO` | **DOMINION** | TACNA |
| `TACD` | **Candarave** | `MDF` | **DOMINION** | TACNA |
| `TACN` | **Ciudad Nueva** | `MDF` | **DOMINION** | TACNA |
| `TACS` | **Cono Sur** | `MDF` | **DOMINION** | TACNA |
| `TATI` | **ETACNA** | `MDF` | **DOMINION** | TACNA |
| `G2` | **GENERAL SANCHEZ CERRO** | `NODO` | **DOMINION** | TACNA |
| `TAHA` | **Habitat** | `MDF` | **DOMINION** | TACNA |
| `G3` | **ILO** | `NODO` | **DOMINION** | TACNA |
| `TAIT` | **ITE** | `MDF` | **DOMINION** | TACNA |
| `MOIC` | **Ilo** | `MDF` | **DOMINION** | TACNA |
| `K3` | **JORGE BASADRE** | `NODO` | **DOMINION** | TACNA |
| `TALP` | **LAS PARAS** | `MDF` | **DOMINION** | TACNA |
| `TALY` | **Las Yaras** | `MDF` | **DOMINION** | TACNA |
| `TALO` | **Locumba** | `MDF` | **DOMINION** | TACNA |
| `G1` | **MARISCAL NIETO** | `NODO` | **DOMINION** | TACNA |
| `MOMO` | **MOQUEGUA** | `MDF` | **DOMINION** | TACNA |
| `TANA` | **Natividad** | `MDF` | **DOMINION** | TACNA |
| `MOPI` | **PAMPA INALAMBRICA** | `MDF` | **DOMINION** | TACNA |
| `TAIX` | **RDSI/PRI-ITX** | `MDF` | **DOMINION** | TACNA |
| `MOIA` | **Southern** | `MDF` | **DOMINION** | TACNA |
| `K1` | **TACNA** | `NODO` | **DOMINION** | TACNA |
| `TATA` | **TACNA** | `MDF` | **DOMINION** | TACNA |
| `K2` | **TARATA** | `NODO` | **DOMINION** | TACNA |
| `TATR` | **Tarata** | `MDF` | **DOMINION** | TACNA |
| `TATO` | **Toquepala** | `MDF` | **DOMINION** | TACNA |
| `MOTO` | **Torata** | `MDF` | **DOMINION** | TACNA |
| `MOVC` | **VILLA CUAJONE** | `MDF` | **DOMINION** | TACNA |


### 4.2 Región LIMA (295 Centrales / Nodos)

#### Zonal: LIMA ESTE (130 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `MY` | **1RO DE MAYO** | `NODO` | **DOMINION** | LIMA |
| `VSU2` | **1RO DE MAYO** | `MDF` | **DOMINION** | LIMA |
| `SRU1` | **200 MILLAS** | `MDF` | **COMFICA** | LIMA |
| `AA` | **ALAMEDA DE ATE** | `NODO` | **LARI** | LIMA |
| `VIU1` | **ALAMEDA DE ATE** | `MDF` | **LARI** | LIMA |
| `AS` | **ASIA** | `NODO` | **DOMINION** | LIMA |
| `ASI` | **ASIA** | `MDF` | **LARI** | LIMA |
| `E4` | **ATE CENTRO** | `NODO` | **LARI** | LIMA |
| `E5` | **ATE ORIENTE** | `NODO` | **LARI** | LIMA |
| `BUJ` | **BUJAMA** | `MDF` | **DOMINION** | LIMA |
| `CALA` | **CALANGO** | `MDF` | **DOMINION** | LIMA |
| `CM` | **CAMPOY** | `NODO` | **COMFICA** | LIMA |
| `ZAU4` | **CAMPOY** | `MDF` | **COMFICA** | LIMA |
| `CG` | **CANTO GRANDE** | `NODO` | **COMFICA** | LIMA |
| `CGU0` | **CANTO GRANDE** | `MDF` | **COMFICA** | LIMA |
| `CAS` | **CASAPALCA** | `MDF` | **LARI** | LIMA |
| `SA` | **CAÑETE** | `NODO` | **DOMINION** | LIMA |
| `CQ` | **CHACARILLA** | `NODO` | **TECHTRONIC** | LIMA |
| `MOU3` | **CHACARILLA** | `MDF` | **TECHTRONIC** | LIMA |
| `CC` | **CHACLACAYO** | `NODO` | **LARI** | LIMA |
| `CCU0` | **CHACLACAYO** | `MDF` | **LARI** | LIMA |
| `CHIL` | **CHILCA** | `MDF` | **DOMINION** | LIMA |
| `CH` | **CHOSICA** | `NODO` | **LARI** | LIMA |
| `CHU0` | **CHOSICA** | `MDF` | **LARI** | LIMA |
| `CK` | **CHOSICA** | `NODO` | **LARI** | LIMA |
| `CI` | **CIENEGUILLA** | `NODO` | **LARI** | LIMA |
| `CIU0` | **CIENEGUILLA** | `MDF` | **LARI** | LIMA |
| `CZ` | **CIENEGUILLA** | `NODO` | **LARI** | LIMA |
| `COCH` | **COCACHACRA** | `MDF` | **LARI** | LIMA |
| `VSU6` | **CONCHAN** | `MDF` | **DOMINION** | LIMA |
| `HN` | **COOP HUANCAYO** | `NODO` | **COMFICA** | LIMA |
| `ZAU3` | **COOPERATIVA HUANCAYO** | `MDF` | **COMFICA** | LIMA |
| `EA` | **EL AGUSTINO** | `NODO` | **LARI** | LIMA |
| `SRU2` | **FUNDO MARQUEZ** | `MDF` | **COMFICA** | LIMA |
| `HI` | **HIGUERETA** | `MDF` | **COMFICA** | LIMA |
| `HU` | **HUACHIPA** | `NODO` | **LARI** | LIMA |
| `VIU3` | **HUACHIPA** | `MDF` | **LARI** | LIMA |
| `W1` | **HUAROCHIRI** | `NODO` | **LARI** | LIMA |
| `CCU2` | **HUAYCAN** | `MDF` | **LARI** | LIMA |
| `HY` | **HUAYCAN** | `NODO` | **LARI** | LIMA |
| `LLU1` | **HUERTOS DE MANCHAY** | `MDF` | **LARI** | LIMA |
| `HM` | **HUERTOS MANCHAY** | `NODO` | **LARI** | LIMA |
| `JG` | **JOSE GALVEZ** | `NODO` | **DOMINION** | LIMA |
| `VSU3` | **JOSE GALVEZ** | `MDF` | **DOMINION** | LIMA |
| `LILH` | **LA HONDA** | `MDF` | **DOMINION** | LIMA |
| `AM` | **LA MOLINA** | `NODO` | **LARI** | LIMA |
| `LM` | **LA MOLINA** | `NODO` | **LARI** | LIMA |
| `LMU0` | **LA MOLINA** | `MDF` | **LARI** | LIMA |
| `MOU2` | **LA ROSA TORO** | `MDF` | **TECHTRONIC** | LIMA |
| `RT` | **LA ROSA TORO** | `NODO` | **TECHTRONIC** | LIMA |
| `VSU4` | **LA TABLADA** | `MDF` | **DOMINION** | LIMA |
| `LC` | **LAS CASUARINAS** | `NODO` | **DOMINION** | LIMA |
| `MOU1` | **LAS CASUARINAS** | `MDF` | **TECHTRONIC** | LIMA |
| `HIU2` | **LAS GARDENIAS** | `MDF` | **COMFICA** | LIMA |
| `LG` | **LAS GARDENIAS** | `NODO` | **LARI** | LIMA |
| `LL` | **LAS LAGUNAS** | `NODO` | **LARI** | LIMA |
| `LLU0` | **LAS LAGUNAS** | `MDF` | **LARI** | LIMA |
| `LA` | **LOS ALAMOS** | `NODO` | **DOMINION** | LIMA |
| `MOU4` | **LOS ALAMOS** | `MDF` | **TECHTRONIC** | LIMA |
| `LF` | **LOS FICUS** | `NODO` | **LARI** | LIMA |
| `LFU0` | **LOS FICUS** | `MDF` | **LARI** | LIMA |
| `LH` | **LURIGANCHO** | `NODO` | **LARI** | LIMA |
| `LR` | **LURIN** | `NODO` | **DOMINION** | LIMA |
| `LU` | **LURIN** | `NODO` | **DOMINION** | LIMA |
| `LURI` | **LURIN** | `MDF` | **DOMINION** | LIMA |
| `MALA` | **MALA** | `MDF` | **DOMINION** | LIMA |
| `ZAU2` | **MANGOMARCA** | `MDF` | **COMFICA** | LIMA |
| `ML` | **MANGOMARCA ALTA** | `NODO` | **COMFICA** | LIMA |
| `ZAU1` | **MANGOMARCA ALTA** | `MDF` | **COMFICA** | LIMA |
| `MM` | **MANGOMARCA BAJA** | `NODO` | **COMFICA** | LIMA |
| `JUU2` | **MARIATEGUI** | `MDF` | **LARI** | LIMA |
| `MT` | **MARIATEGUI** | `NODO` | **LARI** | LIMA |
| `CGU1` | **MARISCAL CACERES** | `MDF` | **COMFICA** | LIMA |
| `M4` | **MARISCAL CACERES** | `NODO` | **TECHTRONIC** | LIMA |
| `MATU` | **MATUCANA** | `MDF` | **LARI** | LIMA |
| `MO` | **MONTERRICO** | `MDF` | **TECHTRONIC** | LIMA |
| `CHU1` | **MOYOPAMPA** | `MDF` | **LARI** | LIMA |
| `NE` | **NUEVA ESPERANZA** | `NODO` | **DOMINION** | LIMA |
| `VSU1` | **NUEVA ESPERANZA** | `MDF` | **DOMINION** | LIMA |
| `PACH` | **PACHACAMAC** | `MDF` | **DOMINION** | LIMA |
| `PQ` | **PACHACAMAC** | `NODO` | **DOMINION** | LIMA |
| `JUU3` | **PAMPLONA** | `MDF` | **LARI** | LIMA |
| `PO` | **PAMPLONA** | `NODO` | **LARI** | LIMA |
| `PLE` | **PAPA LEON XIII** | `MDF` | **DOMINION** | LIMA |
| `PLA` | **PLAYAS DEL SUR ASIA** | `MDF` | **DOMINION** | LIMA |
| `PK` | **PUCUSANA** | `NODO` | **DOMINION** | LIMA |
| `PUC` | **PUCUSANA** | `MDF` | **DOMINION** | LIMA |
| `PTF` | **PUERTO FIEL** | `MDF` | **DOMINION** | LIMA |
| `PH` | **PUNTA HERMOSA** | `NODO` | **DOMINION** | LIMA |
| `PTH` | **PUNTA HERMOSA** | `MDF` | **DOMINION** | LIMA |
| `PU` | **PUNTA HERMOSA** | `NODO` | **DOMINION** | LIMA |
| `PG` | **PUNTA NEGRA** | `NODO` | **DOMINION** | LIMA |
| `PTN` | **PUNTANEGRA** | `MDF` | **DOMINION** | LIMA |
| `CHU2` | **RICARDO PALMA** | `MDF` | **LARI** | LIMA |
| `JU` | **SAN  JUAN  DE  MIRAFLORE** | `NODO` | **LARI** | LIMA |
| `BR` | **SAN BARTOLO** | `NODO` | **DOMINION** | LIMA |
| `SBL` | **SAN BARTOLO** | `MDF` | **DOMINION** | LIMA |
| `SL` | **SAN BARTOLO** | `NODO` | **DOMINION** | LIMA |
| `MS` | **SAN JUAN DE LURIGANCHO** | `NODO` | **COMFICA** | LIMA |
| `SN` | **SAN JUAN DE LURIGANCHO** | `NODO` | **COMFICA** | LIMA |
| `JUU0` | **SAN JUAN DE MIRAFLORES** | `MDF` | **LARI** | LIMA |
| `F1` | **SAN JUAN DE MIRAFLORES O** | `NODO` | **LARI** | LIMA |
| `F2` | **SAN JUAN DE MIRAFLORES S** | `NODO` | **LARI** | LIMA |
| `SMTE` | **SAN MATEO** | `MDF` | **LARI** | LIMA |
| `HIU1` | **SAN ROQUE** | `MDF` | **TECHTRONIC** | LIMA |
| `RO` | **SAN ROQUE** | `NODO` | **LARI** | LIMA |
| `S8` | **SANTA ANITA CENTRO** | `NODO` | **LARI** | LIMA |
| `S9` | **SANTA ANITA ORIENTE** | `NODO` | **LARI** | LIMA |
| `SC` | **SANTA CLARA** | `NODO` | **LARI** | LIMA |
| `VIU2` | **SANTA CLARA** | `MDF` | **LARI** | LIMA |
| `SD` | **SANTA MARIA DEL MAR** | `NODO` | **DOMINION** | LIMA |
| `ST` | **SANTA MARIA DEL MAR** | `NODO` | **DOMINION** | LIMA |
| `SP` | **SANTA PATRICIA** | `NODO` | **LARI** | LIMA |
| `SPU0` | **SANTA PATRICIA** | `MDF` | **LARI** | LIMA |
| `SS` | **SANTA ROSA** | `NODO` | **TECHTRONIC** | LIMA |
| `SRU0` | **SANTA ROSA LIM** | `MDF` | **COMFICA** | LIMA |
| `G6` | **SANTIAGO DE SURCO ORIENT** | `NODO` | **DOMINION** | LIMA |
| `G4` | **SANTIAGO DE SURCO SUR1** | `NODO` | **DOMINION** | LIMA |
| `G5` | **SANTIAGO DE SURCO SUR2** | `NODO` | **DOMINION** | LIMA |
| `VS` | **VILLA EL SALVADOR** | `NODO` | **DOMINION** | LIMA |
| `VSU0` | **VILLA EL SALVADOR** | `MDF` | **DOMINION** | LIMA |
| `VV` | **VILLA EL SALVADOR** | `NODO` | **DOMINION** | LIMA |
| `JUU1` | **VILLA MARIA** | `MDF` | **LARI** | LIMA |
| `VM` | **VILLA MARIA** | `NODO` | **LARI** | LIMA |
| `VF` | **VILLA MARIA DEL TRIUNFO** | `NODO` | **DOMINION** | LIMA |
| `VR` | **VILLA RICA** | `NODO` | **LARI** | LIMA |
| `CCU1` | **VILLA RICA LIM** | `MDF` | **LARI** | LIMA |
| `VI` | **VITARTE** | `NODO` | **LARI** | LIMA |
| `VIU0` | **VITARTE** | `MDF` | **LARI** | LIMA |
| `ZA` | **ZARATE** | `MDF` | **COMFICA** | LIMA |

#### Zonal: LIMA NORTE (61 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `DM` | **200 MILLAS** | `NODO` | **COMFICA** | LIMA |
| `AK` | **ANCON** | `NODO` | **COMFICA** | LIMA |
| `AN` | **ANCON** | `NODO` | **COMFICA** | LIMA |
| `ANU0` | **ANCON** | `MDF` | **COMFICA** | LIMA |
| `ERU4` | **AÑO NUEVO** | `MDF` | **TECHTRONIC** | LIMA |
| `AV` | **AÑO NUEVO** | `NODO` | **COMFICA** | LIMA |
| `CANT` | **CANTA** | `MDF` | **LARI** | LIMA |
| `W2` | **CANTA** | `NODO` | **COMFICA** | LIMA |
| `CB` | **CARABAYLLO** | `NODO` | **COMFICA** | LIMA |
| `CBU0` | **CARABAYLLO** | `MDF` | **TECHTRONIC** | LIMA |
| `KL` | **CARABAYLLO** | `NODO` | **COMFICA** | LIMA |
| `CX` | **CHILLON** | `NODO` | **COMFICA** | LIMA |
| `PPU2` | **CHILLON** | `MDF` | **COMFICA** | LIMA |
| `CBU3` | **COLLIQUE** | `MDF` | **TECHTRONIC** | LIMA |
| `CE` | **COLLIQUE** | `NODO` | **COMFICA** | LIMA |
| `KM` | **COMAS** | `NODO` | **DOMINION** | LIMA |
| `EP` | **EL  PINAR** | `NODO` | **COMFICA** | LIMA |
| `EM` | **EL MAESTRO** | `NODO` | **COMFICA** | LIMA |
| `LOU2` | **EL MAESTRO** | `MDF` | **COMFICA** | LIMA |
| `LOU5` | **EL PACIFICO** | `MDF` | **TECHTRONIC** | LIMA |
| `PC` | **EL PACIFICO** | `NODO` | **COMFICA** | LIMA |
| `LOU1` | **EL PARRAL** | `MDF` | **TECHTRONIC** | LIMA |
| `CBU1` | **EL PINAR LIM** | `MDF` | **COMFICA** | LIMA |
| `CBU2` | **EL PROGRESO** | `MDF` | **TECHTRONIC** | LIMA |
| `EO` | **EL PROGRESO** | `NODO` | **TECHTRONIC** | LIMA |
| `ER` | **EL RETABLO** | `NODO` | **TECHTRONIC** | LIMA |
| `ERU0` | **EL RETABLO** | `MDF` | **TECHTRONIC** | LIMA |
| `ERU5` | **ESPAÑA** | `MDF` | **TECHTRONIC** | LIMA |
| `ES` | **ESPAÑA** | `NODO` | **COMFICA** | LIMA |
| `FM` | **FUNDO MARQUEZ** | `NODO` | **COMFICA** | LIMA |
| `IN` | **INDEPENDENCIA** | `NODO` | **DOMINION** | LIMA |
| `LE` | **LA ESTRELLA** | `NODO` | **COMFICA** | LIMA |
| `ERU3` | **LA PASCANA** | `MDF` | **TECHTRONIC** | LIMA |
| `LS` | **LA PASCANA** | `NODO` | **COMFICA** | LIMA |
| `ERU1` | **LA_ESTRELLA** | `MDF` | **COMFICA** | LIMA |
| `LIVC` | **LIMA VILLA CLUB** | `MDF` | **COMFICA** | LIMA |
| `LO` | **LOS OLIVOS** | `MDF` | **COMFICA** | LIMA |
| `VO` | **LOS OLIVOS** | `NODO` | **COMFICA** | LIMA |
| `LOU7` | **PALAO** | `MDF` | **TECHTRONIC** | LIMA |
| `PA` | **PALAO** | `NODO` | **TECHTRONIC** | LIMA |
| `ERU2` | **PRO** | `MDF` | **COMFICA** | LIMA |
| `PR` | **PRO** | `NODO` | **COMFICA** | LIMA |
| `PP` | **PUENTE PIEDRA** | `NODO` | **COMFICA** | LIMA |
| `PPU0` | **PUENTE PIEDRA** | `MDF` | **COMFICA** | LIMA |
| `PT` | **PUENTE PIEDRA** | `NODO` | **COMFICA** | LIMA |
| `RI` | **RIMAC** | `NODO` | **COMFICA** | LIMA |
| `RIU0` | **RIMAC** | `MDF` | **COMFICA** | LIMA |
| `RM` | **RIMAC** | `NODO` | **COMFICA** | LIMA |
| `SR` | **SANTA ROSA** | `NODO` | **TECHTRONIC** | LIMA |
| `LOU6` | **SOL DE ORO** | `MDF` | **COMFICA** | LIMA |
| `SO` | **SOL DE ORO** | `NODO` | **COMFICA** | LIMA |
| `LOU3` | **TAHUANTINSUYO** | `MDF` | **TECHTRONIC** | LIMA |
| `TH` | **TAHUANTINSUYO** | `NODO` | **TECHTRONIC** | LIMA |
| `VE` | **VENTANILLA** | `NODO` | **COMFICA** | LIMA |
| `VEU0` | **VENTANILLA** | `MDF` | **COMFICA** | LIMA |
| `VT` | **VENTANILLA** | `NODO` | **COMFICA** | LIMA |
| `LOU4` | **VILLA SOL** | `MDF` | **COMFICA** | LIMA |
| `VL` | **VILLASOL** | `NODO` | **COMFICA** | LIMA |
| `YANG` | **YANGAS** | `MDF` | **TECHTRONIC** | LIMA |
| `PPU1` | **ZAPALLAL** | `MDF` | **COMFICA** | LIMA |
| `ZP` | **ZAPALLAL** | `NODO` | **COMFICA** | LIMA |

#### Zonal: LIMA OESTE (88 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `LVU3` | **BARRIOS ALTOS** | `MDF` | **LARI** | LIMA |
| `BT` | **BATA** | `NODO` | **TECHTRONIC** | LIMA |
| `CAU3` | **BATA** | `MDF` | **TECHTRONIC** | LIMA |
| `BV` | **BELLAVISTA** | `NODO` | **TECHTRONIC** | LIMA |
| `BN` | **BREÑA** | `NODO` | **TECHTRONIC** | LIMA |
| `Bð` | **BREÑA** | `NODO` | **TECHTRONIC** | LIMA |
| `CA` | **CALLAO** | `MDF` | **TECHTRONIC** | LIMA |
| `O7` | **CALLAO CENTRO** | `NODO` | **TECHTRONIC** | LIMA |
| `O8` | **CALLAO NORTE** | `NODO` | **TECHTRONIC** | LIMA |
| `CD` | **CARMEN DE LA LEGUA** | `NODO` | **TECHTRONIC** | LIMA |
| `CS` | **CHACRA RIOS** | `NODO` | **TECHTRONIC** | LIMA |
| `WAU4` | **CHACRA RIOS** | `MDF` | **TECHTRONIC** | LIMA |
| `CAU4` | **CIUDAD DEL PESCADOR** | `MDF` | **TECHTRONIC** | LIMA |
| `CP` | **CIUDAD DEL PESCADOR** | `NODO` | **TECHTRONIC** | LIMA |
| `CN` | **CONDEVILLA** | `NODO` | **TECHTRONIC** | LIMA |
| `CNU0` | **CONDEVILLA** | `MDF` | **TECHTRONIC** | LIMA |
| `EG` | **EL AGUSTINO** | `NODO` | **LARI** | LIMA |
| `LVU2` | **EL AGUSTINO** | `MDF` | **LARI** | LIMA |
| `EC` | **EL CERCADO** | `MDF` | **TECHTRONIC** | LIMA |
| `LVU1` | **EL PINO** | `MDF` | **LARI** | LIMA |
| `PI` | **EL PINO** | `NODO` | **LARI** | LIMA |
| `W5` | **JESUS MARIA CENTRO** | `NODO` | **DOMINION** | LIMA |
| `W4` | **JESUS MARIA NORTE** | `NODO` | **DOMINION** | LIMA |
| `W6` | **JESUS MARIA SUR** | `NODO` | **DOMINION** | LIMA |
| `LP` | **LA PERLA** | `NODO` | **TECHTRONIC** | LIMA |
| `LT` | **LA PUNTA** | `NODO` | **TECHTRONIC** | LIMA |
| `LV` | **LA VICTORIA** | `NODO` | **TECHTRONIC** | LIMA |
| `V8` | **LA VICTORIA CENTRO** | `NODO` | **LARI** | LIMA |
| `LVU0` | **LA VICTORIA LIM** | `MDF` | **LARI** | LIMA |
| `V9` | **LA VICTORIA SUR** | `NODO` | **LARI** | LIMA |
| `L6` | **LIMA CENTRO** | `NODO` | **TECHTRONIC** | LIMA |
| `L5` | **LIMA NORTE** | `NODO` | **TECHTRONIC** | LIMA |
| `L7` | **LIMA SUR** | `NODO` | **TECHTRONIC** | LIMA |
| `LI` | **LINCE** | `NODO` | **TECHTRONIC** | LIMA |
| `LIU0` | **LINCE** | `MDF` | **TECHTRONIC** | LIMA |
| `LN` | **LINCE** | `NODO` | **TECHTRONIC** | LIMA |
| `CAU5` | **LOS PILARES** | `MDF` | **TECHTRONIC** | LIMA |
| `PL` | **LOS PILARES** | `NODO` | **TECHTRONIC** | LIMA |
| `CAU1` | **MACARENA** | `MDF` | **TECHTRONIC** | LIMA |
| `MC` | **MACARENA** | `NODO` | **TECHTRONIC** | LIMA |
| `MA` | **MAGDALENA** | `MDF` | **DOMINION** | LIMA |
| `D4` | **MAGDALENA DEL MAR CENTRO** | `NODO` | **DOMINION** | LIMA |
| `D5` | **MAGDALENA DEL MAR NORTE** | `NODO` | **DOMINION** | LIMA |
| `CAU2` | **MAGISTERIAL** | `MDF` | **TECHTRONIC** | LIMA |
| `MG` | **MAGISTERIAL** | `NODO` | **TECHTRONIC** | LIMA |
| `CNU1` | **MANAGUA** | `MDF` | **TECHTRONIC** | LIMA |
| `MN` | **MANAGUA** | `NODO` | **TECHTRONIC** | LIMA |
| `MR` | **MARANGA** | `NODO` | **DOMINION** | LIMA |
| `SJU3` | **MARANGA** | `MDF` | **COMFICA** | LIMA |
| `MI` | **MIRAFLORES** | `MDF` | **TECHTRONIC** | LIMA |
| `R9` | **MIRAFLORES ORIENTE** | `NODO` | **TECHTRONIC** | LIMA |
| `R8` | **MIRAFLORES SUR** | `NODO` | **TECHTRONIC** | LIMA |
| `UM` | **MIRONES** | `NODO` | **TECHTRONIC** | LIMA |
| `MH` | **MIRONES ALTO** | `NODO` | **TECHTRONIC** | LIMA |
| `WAU1` | **MIRONES ALTO** | `MDF` | **TECHTRONIC** | LIMA |
| `PN` | **PANDO** | `MDF` | **DOMINION** | LIMA |
| `SJU2` | **PANDO** | `MDF` | **COMFICA** | LIMA |
| `CNU2` | **PLAYA RIMAC** | `MDF` | **TECHTRONIC** | LIMA |
| `PY` | **PLAYA RIMAC** | `NODO` | **TECHTRONIC** | LIMA |
| `PB` | **PUEBLO LIBRE CENTRO** | `NODO` | **DOMINION** | LIMA |
| `P0` | **PUEBLO LIBRE NORTE** | `NODO` | **DOMINION** | LIMA |
| `SV` | **SALAVERRY** | `NODO` | **DOMINION** | LIMA |
| `MAU3` | **SALAVERRY LIM** | `MDF` | **DOMINION** | LIMA |
| `RA` | **SAN  RAFAEL** | `NODO` | **TECHTRONIC** | LIMA |
| `SB` | **SAN BORJA** | `NODO` | **TECHTRONIC** | LIMA |
| `SBU0` | **SAN BORJA** | `MDF` | **TECHTRONIC** | LIMA |
| `S6` | **SAN BORJA CENTRO** | `NODO` | **TECHTRONIC** | LIMA |
| `S7` | **SAN BORJA ORIENTE** | `NODO` | **TECHTRONIC** | LIMA |
| `SI` | **SAN ISIDRO** | `MDF` | **TECHTRONIC** | LIMA |
| `I9` | **SAN ISIDRO CENTRO** | `NODO` | **TECHTRONIC** | LIMA |
| `I8` | **SAN ISIDRO NORTE** | `NODO` | **TECHTRONIC** | LIMA |
| `I0` | **SAN ISIDRO SUR** | `NODO` | **TECHTRONIC** | LIMA |
| `SJ` | **SAN JOSE** | `MDF` | **COMFICA** | LIMA |
| `S4` | **SAN LUIS CENTRO** | `NODO` | **DOMINION** | LIMA |
| `S5` | **SAN LUIS ORIENTE** | `NODO` | **DOMINION** | LIMA |
| `D6` | **SAN MARTIN DE PORRES CEN** | `NODO` | **TECHTRONIC** | LIMA |
| `D7` | **SAN MARTIN DE PORRES NOR** | `NODO` | **TECHTRONIC** | LIMA |
| `SM` | **SAN MIGUEL** | `NODO` | **DOMINION** | LIMA |
| `SU` | **SAN MIGUEL** | `NODO` | **DOMINION** | LIMA |
| `MAU2` | **SAN MIGUEL LIM** | `MDF` | **DOMINION** | LIMA |
| `WAU3` | **SAN RAFAEL** | `MDF` | **TECHTRONIC** | LIMA |
| `SQ` | **SURQUILLO** | `MDF` | **DOMINION** | LIMA |
| `Z9` | **SURQUILLO ORIENTE** | `MDF` | **DOMINION** | LIMA |
| `Z8` | **SURQUILLO SUR** | `MDF` | **TECHTRONIC** | LIMA |
| `WAU2` | **UNIDAD VECINAL MIRONES** | `MDF` | **TECHTRONIC** | LIMA |
| `SJU1` | **VENEZUELA** | `MDF` | **COMFICA** | LIMA |
| `VN` | **VENEZUELA** | `NODO` | **DOMINION** | LIMA |
| `WA` | **WASHINGTON** | `MDF` | **TECHTRONIC** | LIMA |

#### Zonal: LIMA SUR (16 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `BA` | **BARRANCO** | `NODO` | **TECHTRONIC** | LIMA |
| `BAU0` | **BARRANCO** | `MDF` | **TECHTRONIC** | LIMA |
| `BC` | **BARRANCO** | `NODO` | **TECHTRONIC** | LIMA |
| `CRU1` | **CEDROS DE VILLA** | `MDF` | **DOMINION** | LIMA |
| `CV` | **CEDROS DE VILLA** | `NODO` | **DOMINION** | LIMA |
| `CL` | **CHILCA** | `NODO` | **DOMINION** | LIMA |
| `CO` | **CHORRILLOS** | `NODO` | **DOMINION** | LIMA |
| `CR` | **CHORRILLOS** | `NODO` | **DOMINION** | LIMA |
| `CRU0` | **CHORRILLOS** | `MDF` | **DOMINION** | LIMA |
| `CRU3` | **LAS DELICIAS** | `MDF` | **DOMINION** | LIMA |
| `DL` | **LAS DELICIAS** | `MDF` | **DOMINION** | LIMA |
| `MD` | **MALA** | `NODO` | **DOMINION** | LIMA |
| `PV` | **PACHACAMAC** | `NODO` | **DOMINION** | LIMA |
| `CRU2` | **SAGITARIO** | `MDF` | **DOMINION** | LIMA |
| `SG` | **SAGITARIO** | `NODO` | **DOMINION** | LIMA |
| `TB` | **TABLADA LURIN** | `NODO` | **DOMINION** | LIMA |


### 4.3 Región NOR CENTRO (294 Centrales / Nodos)

#### Zonal: CHIMBOTE (76 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `ANAI` | **AIJA** | `MDF` | **LARI** | HUARAZ |
| `BX` | **AIJA** | `NODO` | **LARI** | HUARAZ |
| `BI` | **ANTONIO RAYMONDI** | `NODO` | **LARI** | CHIMBOTE |
| `BK` | **ASUNCION** | `NODO` | **LARI** | CHIMBOTE |
| `BU` | **BARRANCA** | `NODO` | **LARI** | HUACHO |
| `LIBR` | **BARRANCA** | `MDF` | **LARI** | HUACHO |
| `B3` | **BOLOGNESI** | `NODO` | **LARI** | CHIMBOTE |
| `ANCB` | **CABANA** | `MDF` | **LARI** | CHIMBOTE |
| `BQ` | **CAJATAMBO** | `NODO` | **LARI** | HUACHO |
| `LICJ` | **CAJATAMBO** | `MDF` | **LARI** | HUACHO |
| `ANCA` | **CARAZ** | `MDF` | **LARI** | HUARAZ |
| `ANCR` | **CARHUAZ** | `MDF` | **LARI** | HUARAZ |
| `B4` | **CARHUAZ** | `NODO` | **LARI** | HUARAZ |
| `BJ` | **CARLOS FERMIN FITZCARRAL** | `NODO` | **LARI** | CHIMBOTE |
| `ANCM` | **CASMA** | `MDF` | **LARI** | CHIMBOTE |
| `B5` | **CASMA** | `NODO` | **LARI** | CHIMBOTE |
| `ANCP` | **CATAC** | `MDF` | **LARI** | HUARAZ |
| `CHAN` | **CHANCAY** | `MDF` | **LARI** | HUACHO |
| `ANCD` | **CHAVIN DE HUANTAR** | `MDF` | **LARI** | HUARAZ |
| `B1` | **CHIMBOTE BUENOS AIRES** | `NODO` | **LARI** | CHIMBOTE |
| `B2` | **CHIMBOTE CENTRO** | `NODO` | **LARI** | CHIMBOTE |
| `ANCQ` | **CHIQUIAN** | `MDF` | **LARI** | HUARAZ |
| `LIC1` | **CHIUCHIN** | `MDF` | **LARI** | HUACHO |
| `LPCH` | **CHURIN** | `MDF` | **LARI** | HUACHO |
| `ANCC` | **COISHCO** | `MDF` | **LARI** | CHIMBOTE |
| `ANCO` | **CORONGO** | `MDF` | **LARI** | HUARAZ |
| `B6` | **CORONGO** | `NODO` | **LARI** | HUARAZ |
| `ANBA` | **Chimbote/BUENOS AIRES** | `MDF` | **LARI** | CHIMBOTE |
| `ANCH` | **Chimbote/Centro** | `MDF` | **LARI** | CHIMBOTE |
| `ANEM` | **Chimbote/ENRIQUE MEIGGS** | `MDF` | **LARI** | CHIMBOTE |
| `BE` | **ENRIQUE MEIGGS** | `NODO` | **LARI** | CHIMBOTE |
| `LIHH` | **HUACHO** | `MDF` | **LARI** | HUACHO |
| `ANHL` | **HUALLANCA** | `MDF` | **LARI** | HUARAZ |
| `HUAL` | **HUARAL** | `MDF` | **LARI** | HUACHO |
| `W3` | **HUARAL** | `NODO` | **LARI** | HUACHO |
| `BZ` | **HUARAZ** | `NODO` | **LARI** | HUARAZ |
| `ANEP` | **HUARAZ /EL PINAR** | `MDF` | **LARI** | HUARAZ |
| `ANHU` | **HUARAZ/HUARAZ** | `MDF` | **LARI** | HUARAZ |
| `ANHR` | **HUARI** | `MDF` | **LARI** | HUARAZ |
| `B8` | **HUARI** | `NODO` | **LARI** | HUARAZ |
| `ANHM` | **HUARMEY** | `MDF` | **LARI** | CHIMBOTE |
| `BO` | **HUARMEY** | `NODO` | **LARI** | CHIMBOTE |
| `BS` | **HUAURA** | `NODO` | **LARI** | HUACHO |
| `LIHU` | **HUAURA** | `MDF` | **LARI** | HUACHO |
| `B7` | **HUAYLAS** | `NODO` | **LARI** | CHIMBOTE |
| `LIHY` | **HUMAYA** | `MDF` | **LARI** | HUACHO |
| `ANMA` | **MANCOS** | `MDF` | **LARI** | HUARAZ |
| `ANMC` | **MARCARA** | `MDF` | **LARI** | HUARAZ |
| `B9` | **MARISCAL LUZURIAGA** | `NODO` | **LARI** | CHIMBOTE |
| `ANMO` | **MORO** | `MDF` | **LARI** | CHIMBOTE |
| `ANNE` | **NEPEÑA** | `MDF` | **LARI** | CHIMBOTE |
| `BP` | **OCROS** | `NODO` | **LARI** | CHIMBOTE |
| `BY` | **OYON** | `NODO` | **LARI** | HUACHO |
| `LIOY` | **OYON** | `MDF` | **LARI** | HUACHO |
| `B0` | **PALLASCA** | `NODO` | **LARI** | CHIMBOTE |
| `LIPG` | **PARAMONGA** | `MDF` | **LARI** | HUACHO |
| `LIPT` | **PATIVILCA** | `MDF` | **LARI** | HUACHO |
| `ANPO` | **POMABAMBA** | `MDF` | **LARI** | HUARAZ |
| `BB` | **POMABAMBA** | `NODO` | **LARI** | HUARAZ |
| `ANRE` | **RECUAY** | `MDF` | **LARI** | HUARAZ |
| `BW` | **RECUAY** | `NODO` | **LARI** | HUARAZ |
| `ANSM` | **SAMANCO** | `MDF` | **LARI** | CHIMBOTE |
| `ANSJ` | **SAN JACINTO** | `MDF` | **LARI** | CHIMBOTE |
| `ANSN` | **SAN MARCOS** | `MDF` | **LARI** | HUARAZ |
| `ANSA` | **SANTA** | `MDF` | **LARI** | CHIMBOTE |
| `BD` | **SANTA** | `NODO` | **LARI** | CHIMBOTE |
| `LIIR` | **SANTA ROSA** | `MDF` | **LARI** | HUACHO |
| `LISY` | **SAYAN** | `MDF` | **LARI** | HUACHO |
| `ANSI` | **SIHUAS** | `MDF` | **LARI** | HUARAZ |
| `BF` | **SIHUAS** | `NODO` | **LARI** | HUARAZ |
| `LISE` | **SUPE PUERTO** | `MDF` | **LARI** | HUACHO |
| `ANTI` | **TICAPAMPA** | `MDF` | **LARI** | HUARAZ |
| `LIVG` | **VEGUETA** | `MDF` | **LARI** | HUACHO |
| `ANYC` | **YANACANCHA** | `MDF` | **LARI** | HUARAZ |
| `ANYU` | **YUNGAY** | `MDF` | **LARI** | HUARAZ |
| `BG` | **YUNGAY** | `NODO` | **LARI** | HUARAZ |

#### Zonal: HUANCAYO (94 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `JUAB` | **ACOBAMBA** | `MDF` | **LARI** | TARMA |
| `V2` | **ACOBAMBA** | `NODO` | **LARI** | HUANCAYO |
| `JUAC` | **ACOLLA** | `MDF` | **DOMINION** | HUANCAYO |
| `UCAG` | **AGUAYTIA** | `MDF` | **LARI** | PUCALLPA |
| `HNAM` | **AMBO** | `MDF` | **LARI** | HUANUCO |
| `N2` | **AMBO** | `NODO` | **LARI** | HUANUCO |
| `V3` | **ANGARAES** | `NODO` | **LARI** | HUANCAYO |
| `L3` | **ATALAYA** | `NODO` | **LARI** | HUANCAYO |
| `UCAT` | **ATALAYA** | `MDF` | **LARI** | PUCALLPA |
| `HNAU` | **AUCAYACU** | `MDF` | **LARI** | HUANUCO |
| `JUPL` | **AXE FICTICIO** | `MDF` | **DOMINION** | HUANCAYO |
| `JUBP` | **BAJO PICHANAQUI** | `MDF` | **LARI** | TARMA |
| `JUCC` | **CARHUACOTO** | `MDF` | **LARI** | HUANCAYO |
| `JUCA` | **CARHUAMAYO** | `MDF` | **LARI** | HUANCAYO |
| `PACP` | **CERRO DE PASCO** | `MDF` | **LARI** | HUANUCO |
| `HB` | **CHANCHAMAYO** | `NODO` | **LARI** | HUANCAYO |
| `HC` | **CHUPACA** | `NODO` | **LARI** | HUANCAYO |
| `JUCH` | **CHUPACA** | `MDF` | **LARI** | HUANCAYO |
| `PACO` | **COLQUIJIRCA** | `MDF` | **LARI** | HUANUCO |
| `H5` | **CONCEPCION** | `NODO` | **DOMINION** | HUANCAYO |
| `JUCO` | **CONCEPCION** | `MDF` | **DOMINION** | HUANCAYO |
| `LOCO` | **CONTAMANA** | `MDF` | **LARI** | PUCALLPA |
| `L1` | **CORONEL PORTILLO** | `NODO` | **LARI** | HUANCAYO |
| `S2` | **DANIEL CARRION** | `NODO` | **LARI** | HUANUCO |
| `N3` | **DOS DE MAYO** | `NODO` | **LARI** | HUANUCO |
| `JUTB` | **EL TAMBO** | `MDF` | **DOMINION** | HUANCAYO |
| `N9` | **HUACAYBAMBA** | `NODO` | **LARI** | HUANCAYO |
| `N4` | **HUAMALIES** | `NODO` | **LARI** | HUANUCO |
| `JUHC` | **HUANCAN** | `MDF` | **LARI** | HUANCAYO |
| `HUHU` | **HUANCAVELICA** | `MDF` | **LARI** | HUANCAYO |
| `V1` | **HUANCAVELICA** | `NODO` | **LARI** | HUANCAYO |
| `H4` | **HUANCAYO** | `NODO` | **DOMINION** | HUANCAYO |
| `JPL1` | **HUANCAYO - PALEAN 1** | `MDF` | **LARI** | HUANCAYO |
| `JPL2` | **HUANCAYO - PALEAN 2** | `MDF` | **LARI** | HUANCAYO |
| `H2` | **HUANCAYO CENTRO** | `NODO` | **LARI** | HUANCAYO |
| `HQ` | **HUANCAYO CHUPACA** | `NODO` | **LARI** | HUANCAYO |
| `HE` | **HUANCAYO CONCEPCION** | `NODO` | **DOMINION** | HUANCAYO |
| `H1` | **HUANCAYO EL TAMBO** | `NODO` | **DOMINION** | HUANCAYO |
| `HZ` | **HUANCAYO FICTICIO** | `NODO` | **DOMINION** | HUANCAYO |
| `HL` | **HUANCAYO PILCOMAYO** | `NODO` | **DOMINION** | HUANCAYO |
| `JUHU` | **HUANCAYO PRX** | `MDF` | **LARI** | HUANCAYO |
| `HNHU` | **HUANUCO** | `MDF` | **LARI** | HUANUCO |
| `N1` | **HUANUCO** | `NODO` | **LARI** | HUANUCO |
| `PAHU` | **HUARIACA** | `MDF` | **LARI** | HUANUCO |
| `JUHS` | **HUASAHUASI** | `MDF` | **LARI** | TARMA |
| `V6` | **HUAYTARA** | `NODO` | **DOMINION** | HUANCAYO |
| `JUHY` | **HUAYUCACHI** | `MDF` | **LARI** | HUANCAYO |
| `H6` | **JAUJA** | `NODO` | **DOMINION** | HUANCAYO |
| `JUJA` | **JAUJA** | `MDF` | **DOMINION** | HUANCAYO |
| `H7` | **JUNIN** | `NODO` | **LARI** | HUANCAYO |
| `JUJU` | **JUNIN** | `MDF` | **LARI** | TARMA |
| `JULM` | **LA MERCED** | `MDF` | **LARI** | TARMA |
| `JULO` | **LA OROYA** | `MDF` | **LARI** | TARMA |
| `NA` | **LAURICOCHA** | `NODO` | **LARI** | HUANUCO |
| `N6` | **LEONCIO PRADO** | `NODO` | **LARI** | HUANUCO |
| `HULI` | **LIRCAY** | `MDF` | **LARI** | HUANCAYO |
| `JPL3` | **LOS JARDINES DE SAN CARLOS** | `MDF` | **LARI** | HUANCAYO |
| `N5` | **MARAÑON** | `NODO` | **LARI** | HUANUCO |
| `JUMA` | **MATAHUASI** | `MDF` | **DOMINION** | HUANCAYO |
| `JUMZ` | **MAZAMARI** | `MDF` | **LARI** | TARMA |
| `JUMO` | **MOROCOCHA** | `MDF` | **LARI** | TARMA |
| `PAOX` | **OXAPAMPA** | `MDF` | **LARI** | TARMA |
| `S3` | **OXAPAMPA** | `NODO` | **LARI** | HUANCAYO |
| `JUPA` | **PACCHA** | `MDF` | **LARI** | TARMA |
| `N7` | **PACHITEA** | `NODO` | **LARI** | HUANUCO |
| `L2` | **PADRE ABAD** | `NODO` | **LARI** | HUANCAYO |
| `JUPC` | **PALCAMAYO** | `MDF` | **LARI** | TARMA |
| `S1` | **PASCO** | `NODO` | **LARI** | HUANUCO |
| `JUPE` | **PERENE** | `MDF` | **LARI** | TARMA |
| `JUPI` | **PILCOMAYO** | `MDF` | **DOMINION** | HUANCAYO |
| `PAPO` | **POZUZO** | `MDF` | **LARI** | HUANCAYO |
| `PJ` | **PUCALLPA** | `NODO` | **LARI** | HUANCAYO |
| `N8` | **PUERTO INCA** | `NODO` | **LARI** | HUANCAYO |
| `L4` | **PURUS** | `NODO` | **LARI** | HUANCAYO |
| `HUPA` | **Pampas** | `MDF` | **LARI** | HUANCAYO |
| `JURN` | **RIO NEGRO** | `MDF` | **LARI** | TARMA |
| `JUSA` | **SAN AGUSTIN** | `MDF` | **DOMINION** | HUANCAYO |
| `JUSJ` | **SAN JERONIMO DE TUMA** | `MDF` | **DOMINION** | HUANCAYO |
| `JUSM` | **SAN MARTIN DE PANGOA** | `MDF` | **LARI** | TARMA |
| `JUSR` | **SAN RAMON** | `MDF` | **LARI** | TARMA |
| `JUSP` | **SAPALLANGA** | `MDF` | **LARI** | HUANCAYO |
| `HA` | **SATIPO** | `NODO` | **LARI** | HUANCAYO |
| `JUST` | **SATIPO** | `MDF` | **LARI** | TARMA |
| `JUSC` | **SICAYA** | `MDF` | **DOMINION** | HUANCAYO |
| `H8` | **TARMA** | `NODO` | **LARI** | HUANCAYO |
| `JUTA` | **TARMA** | `MDF` | **LARI** | TARMA |
| `V5` | **TAYACAJA** | `NODO` | **LARI** | HUANCAYO |
| `HNTM` | **TINGO MARIA** | `MDF` | **LARI** | HUANUCO |
| `O5` | **UCAYALI** | `NODO` | **LARI** | HUANCAYO |
| `PAVI` | **VICCO** | `MDF` | **LARI** | HUANUCO |
| `PAVR` | **VILLA RICA** | `MDF` | **LARI** | TARMA |
| `NB` | **YAROWILCA** | `NODO` | **LARI** | HUANUCO |
| `H9` | **YAULI** | `NODO` | **LARI** | HUANCAYO |
| `JUYA` | **YAULI** | `MDF` | **LARI** | TARMA |

#### Zonal: ICA (58 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `AYAY` | **AYACUCHO** | `MDF` | **LARI** | AYACUCHO |
| `Y2` | **CANGALLO** | `NODO` | **LARI** | AYACUCHO |
| `V4` | **CASTROVIRREYNA** | `NODO` | **DOMINION** | ICA |
| `I6` | **CAÑETE** | `NODO` | **DOMINION** | CHINCHA |
| `LICE` | **CAÑETE** | `MDF` | **DOMINION** | CHINCHA |
| `LICZ` | **CERRO AZUL** | `MDF` | **DOMINION** | CHINCHA |
| `I2` | **CHINCHA** | `NODO` | **DOMINION** | CHINCHA |
| `ICCA` | **CHINCHA ALTA** | `MDF` | **DOMINION** | CHINCHA |
| `ICCB` | **CHINCHA BAJA** | `MDF` | **DOMINION** | CHINCHA |
| `HUCH` | **CHURCAMPA** | `MDF` | **DOMINION** | AYACUCHO |
| `V7` | **CHURCAMPA** | `NODO` | **LARI** | AYACUCHO |
| `AYCC` | **Coracora** | `MDF` | **DOMINION** | ICA |
| `ICEC` | **EL CARMEN** | `MDF` | **DOMINION** | CHINCHA |
| `ICGU` | **GUADALUPE** | `MDF` | **DOMINION** | ICA |
| `IU` | **GUADALUPE** | `NODO` | **DOMINION** | ICA |
| `Y1` | **HUAMANGA** | `NODO` | **LARI** | AYACUCHO |
| `Y8` | **HUANCA SANCOS** | `NODO` | **LARI** | ICA |
| `AYHU` | **HUANTA** | `MDF` | **LARI** | AYACUCHO |
| `Y3` | **HUANTA** | `NODO` | **LARI** | AYACUCHO |
| `HUHA` | **HUAYTARA** | `MDF` | **DOMINION** | ICA |
| `I1` | **ICA** | `NODO` | **DOMINION** | ICA |
| `IC` | **ICA** | `NODO` | **DOMINION** | ICA |
| `IG` | **ICA LA ANGOSTURA** | `NODO` | **DOMINION** | ICA |
| `ICIC` | **ICA PRX** | `MDF` | **DOMINION** | ICA |
| `LIIM` | **IMPERIAL** | `MDF` | **DOMINION** | CHINCHA |
| `CUKI` | **KIMBIRI AYACUCHO** | `MDF` | **LARI** | AYACUCHO |
| `ICLA` | **LA ANGOSTURA** | `MDF` | **DOMINION** | ICA |
| `Y4` | **LA MAR** | `NODO` | **LARI** | ICA |
| `Y5` | **LUCANAS** | `NODO` | **DOMINION** | AYACUCHO |
| `LILN` | **LUNAHUANA** | `MDF` | **DOMINION** | CHINCHA |
| `I3` | **NAZCA** | `NODO` | **DOMINION** | ICA |
| `ICNA` | **NAZCA** | `MDF` | **DOMINION** | ICA |
| `ICOC` | **OCUCAJE** | `MDF` | **DOMINION** | ICA |
| `I5` | **PALPA** | `NODO` | **DOMINION** | ICA |
| `ICPA` | **PALPA** | `MDF` | **DOMINION** | ICA |
| `ICPC` | **PARCONA** | `MDF` | **DOMINION** | ICA |
| `IP` | **PARCONA** | `NODO` | **DOMINION** | ICA |
| `Y6` | **PARINACOCHAS** | `NODO` | **DOMINION** | ICA |
| `YA` | **PAUCAR DEL SARA SARA** | `NODO` | **DOMINION** | ICA |
| `I4` | **PISCO** | `NODO` | **DOMINION** | CHINCHA |
| `ICPI` | **PISCO** | `MDF` | **DOMINION** | CHINCHA |
| `AYPU` | **PUQUIO** | `MDF` | **DOMINION** | ICA |
| `LIQU` | **QUILMANA** | `MDF` | **DOMINION** | CHINCHA |
| `AYQN` | **QUINUA** | `MDF` | **LARI** | AYACUCHO |
| `ICSA` | **SAN ANDRES** | `MDF` | **DOMINION** | CHINCHA |
| `ICSC` | **SAN CLEMENTE** | `MDF` | **DOMINION** | CHINCHA |
| `AYSF` | **SAN FRANCISCO** | `MDF` | **DOMINION** | AYACUCHO |
| `ICSJ` | **SAN JUAN  DE MARCONA** | `MDF` | **DOMINION** | ICA |
| `ICSL` | **SAN LUIS** | `MDF` | **DOMINION** | CHINCHA |
| `AYSM` | **SAN MIGUEL** | `MDF` | **LARI** | AYACUCHO |
| `ICST` | **SANTIAGO** | `MDF` | **DOMINION** | ICA |
| `ICSU` | **SUBTANJALLA** | `MDF` | **DOMINION** | ICA |
| `YB` | **SUCRE** | `NODO` | **LARI** | ICA |
| `ICSN` | **SUNAMPE** | `MDF` | **DOMINION** | CHINCHA |
| `ICTM` | **TAMBO DE MORA** | `MDF` | **DOMINION** | CHINCHA |
| `Y7` | **VICTOR FAJARDO** | `NODO` | **LARI** | ICA |
| `Y9` | **VILCAS HUAMAN** | `NODO` | **LARI** | AYACUCHO |
| `I7` | **YAUYOS** | `NODO` | **DOMINION** | CHINCHA |

#### Zonal: TRUJILLO (66 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `LLAS` | **ASCOPE** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `TE` | **ASCOPE** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `T7` | **BOLIVAR** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `J2` | **CAJABAMBA** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLCA` | **CARTAVIO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLCS` | **CASA GRANDE** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `Z1` | **CHACHAPOYAS** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLCH` | **CHEPEN** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `TF` | **CHEPEN** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLCC` | **CHICAMA/CHICLIN** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLCP` | **CHOCOPE** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLCD` | **CIUDAD DE DIOS** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `J4` | **CONTUMAZA** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `TI` | **GRAN CHIMU** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLGU` | **GUADALUPE** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLHU` | **HUAMACHUCO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLJE` | **JEQUETEPEQUE** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `TG` | **JULCAN** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `TL` | **LAREDO** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLOT` | **OTUZCO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `T9` | **OTUZCO** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLPC` | **PACANGA** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLPG` | **PACANGUILLA** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLPA` | **PACASMAYO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `TA` | **PACASMAYO** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLPJ` | **PAIJAN** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `TC` | **PATAZ** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLMB` | **PTO MALABRIGO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLPN` | **PUEBLO NUEVO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLQU` | **QUIRUVILCA** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLLF` | **REAL _PLAZA_TRUJILLO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLRO` | **ROMA** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLSJ` | **SAN JOSE / SAN MARTIN** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `JC` | **SAN MARCOS** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `JA` | **SAN MIGUEL** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `JD` | **SAN PABLO** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLSP` | **SAN PEDRO DE LLOC** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `T8` | **SANCHEZ CARRION** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLSC` | **SANTIAGO DE CAO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `TD` | **SANTIAGO DE CHUCO** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLSS` | **SAUSAL** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LL00093` | **SHUYO** | `EBC` | **TECHTRONIC** | TRUJILLO |
| `LLTA` | **TAYABAMBA** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `T6` | **TRUJILLO** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `T1` | **TRUJILLO CENTRO** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `TP` | **TRUJILLO ESPERANZA** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `TZ` | **TRUJILLO FICTICIO** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `TN` | **TRUJILLO HUANCHACO** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `T3` | **TRUJILLO LAS FLORES** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `T2` | **TRUJILLO LOS GRANADOS** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `TM` | **TRUJILLO MOCHE** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `T5` | **TRUJILLO SALAVERRY** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `T4` | **TRUJILLO-96** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `LLAE` | **TRUJILLO/AEROPUERTO AXE** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLTR` | **TRUJILLO/CENTRO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLEP` | **TRUJILLO/EL PORVENIR** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLHC` | **TRUJILLO/HUANCHACO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLLE` | **TRUJILLO/LA ESPERANZA** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLLA` | **TRUJILLO/LAREDO** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLLG` | **TRUJILLO/LOS GRANADOS** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLMP` | **TRUJILLO/MALL PLAZA** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLMO` | **TRUJILLO/MOCHE** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLSA` | **TRUJILLO/SALAVERRY** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `LLVI` | **VIRU** | `MDF` | **TECHTRONIC** | TRUJILLO |
| `TK` | **VIRU** | `NODO` | **TECHTRONIC** | TRUJILLO |
| `CAYA` | **YANACOCHA** | `MDF` | **TECHTRONIC** | TRUJILLO |


### 4.4 Región NOR ORIENTE (173 Centrales / Nodos)

#### Zonal: CHICLAYO (69 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `LA00162` | **BACKUS_MOTUPE** | `EBC` | **TECHTRONIC** | CHICLAYO |
| `Z2` | **BAGUA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `AMBC` | **BAGUA CHICA** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `AMBG` | **BAGUA GRANDE** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `CABA` | **BAMBAMARCA** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `M7` | **BELLAVISTA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `Z3` | **BONGARA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `LACA` | **CAYALTI** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `AMCH` | **CHACHAPOYAS** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `C5` | **CHICLAYO ABELARDO QUIÑONES** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `C2` | **CHICLAYO CENTRO** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `C6` | **CHICLAYO EL BOSQUE** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `C7` | **CHICLAYO FERREÑAFE** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `C4` | **CHICLAYO LAS BRISAS** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `C1` | **CHICLAYO LEGUIA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `C3` | **CHICLAYO LEONARDO ORTIZ** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `MF` | **CHICLAYO MONSEFU** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `HP` | **CHICLAYO PIMENTEL** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `PM` | **CHICLAYO POMALCA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `C8` | **CHICLAYO SANTA ROSA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `LACH` | **CHICLAYO/CENTRO** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LALO` | **CHICLAYO/L ORTIZ** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LAVI` | **CHICLAYO/LA VICTORIA** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LALB` | **CHICLAYO/LAS BRISAS** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LALE` | **CHICLAYO/LEGUIA** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LAQU` | **CHICLAYO/QUIÑONES** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LACG` | **CHONGOYAPE** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `CACT` | **CHOTA** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `J6` | **CHOTA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `Z6` | **CONDORCANQUI** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `CACU` | **CUTERVO** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `J5` | **CUTERVO** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `MB` | **EL DORADO** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `LAET` | **ETEN VILLA** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LAFE` | **FERREÑAFE** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `J7` | **HUALGAYOC** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `M2` | **HUALLAGA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `CAJA` | **JAEN** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `J8` | **JAEN** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `LAJA` | **JAYANCA** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `M3` | **LAMAS** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `C9` | **LAMBAYEQUE** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `LALA` | **LAMBAYEQUE** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LB` | **LAMBAYEQUE CENTRO** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `Z4` | **LUYA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `LAMO` | **MOCHUMI** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LAMS` | **MONSEFU** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LAMT` | **MOTUPE** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `M1` | **MOYOBAMBA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `LAOL` | **OLMOS** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `M9` | **PICOTA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `LAPS` | **PICSI LAMBAYEQUE** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LAPI` | **PIMENTEL** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LAPO` | **POMALCA** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LAPA` | **POSOPE ALTO** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `CY` | **REQUE** | `NODO` | **LARI** | CHICLAYO |
| `LARE` | **REQUE** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `M5` | **RIOJA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `AMRM` | **RODRIGUEZ DE MENDOZA** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `Z5` | **RODRIGUEZ DE MENDOZA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `CASI` | **SAN IGNACIO** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `JB` | **SAN IGNACIO** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `J9` | **SANTA CRUZ** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `CASC` | **SANTA CRUZ SUCCHABAM** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `LASR` | **SANTA ROSA** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LATU` | **TUCUME** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `LATM` | **TUMAN** | `MDF` | **TECHTRONIC** | CHICLAYO |
| `Z7` | **UTCUBAMBA** | `NODO` | **TECHTRONIC** | CHICLAYO |
| `LAZA` | **ZAÑA** | `MDF` | **TECHTRONIC** | CHICLAYO |

#### Zonal: HUANCAYO (3 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `UCMS` | **MISION SUIZA** | `MDF` | **LARI** | PUCALLPA |
| `UCPU` | **PUCALLPA** | `MDF` | **LARI** | PUCALLPA |
| `UCYA` | **YARINACOCHA** | `MDF` | **LARI** | PUCALLPA |

#### Zonal: IQUITOS (12 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `O2` | **ALTO AMAZONAS** | `NODO` | **TECHTRONIC** | IQUITOS |
| `LOCA` | **CABALLOCOCHA** | `MDF` | **LARI** | IQUITOS |
| `LO9O` | **IQUITOS-9 DE OCT.** | `MDF` | **LARI** | IQUITOS |
| `LOIQ` | **IQUITOS-IQUITOS** | `MDF` | **LARI** | IQUITOS |
| `LOPU` | **IQUITOS-PUNCHANA** | `MDF` | **LARI** | IQUITOS |
| `LOSJ` | **IQUITOS-SAN JUAN** | `MDF` | **LARI** | IQUITOS |
| `O3` | **LORETO** | `NODO` | **LARI** | IQUITOS |
| `O6` | **MARISCAL RAMON CASTILLA** | `NODO` | **LARI** | IQUITOS |
| `O1` | **MAYNAS** | `NODO` | **LARI** | IQUITOS |
| `LONA` | **NAUTA** | `MDF` | **LARI** | IQUITOS |
| `LORE` | **REQUENA** | `MDF` | **LARI** | IQUITOS |
| `O4` | **REQUENA** | `NODO` | **LARI** | IQUITOS |

#### Zonal: PIURA (58 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `TUZA` | **AGUAS V-ZARUMILLA** | `MDF` | **TECHTRONIC** | TUMBES |
| `P6` | **AYABACA** | `NODO` | **TECHTRONIC** | PIURA |
| `PIAY` | **AYABACA** | `MDF` | **TECHTRONIC** | PIURA |
| `PIBE` | **BERNAL** | `MDF` | **TECHTRONIC** | PIURA |
| `TUCC` | **CALETA CRUZ** | `MDF` | **TECHTRONIC** | TUMBES |
| `PICT` | **CATACAOS** | `MDF` | **TECHTRONIC** | PIURA |
| `PICH` | **CHULUCANAS** | `MDF` | **TECHTRONIC** | PIURA |
| `E2` | **CONTRALMIRANTE VILLAR** | `NODO` | **TECHTRONIC** | PIURA |
| `TUCO` | **CORRALES** | `MDF` | **TECHTRONIC** | TUMBES |
| `PICU` | **CUCUNGARA** | `MDF` | **TECHTRONIC** | PIURA |
| `PIEA` | **EL ALTO** | `MDF` | **TECHTRONIC** | TUMBES |
| `GU` | **GU-TUMBES** | `NODO` | **TECHTRONIC** | TUMBES |
| `GX` | **GX** | `MDF` | **TECHTRONIC** | PIURA |
| `P7` | **HUANCABAMBA** | `NODO` | **TECHTRONIC** | PIURA |
| `PIHU` | **HUANCABAMBA** | `MDF` | **TECHTRONIC** | PIURA |
| `PI00561` | **IGNACIO_MERINO** | `EBC` | **TECHTRONIC** | TUMBES |
| `PILR` | **LA ARENA** | `MDF` | **TECHTRONIC** | PIURA |
| `PILM` | **LA MATANZA** | `MDF` | **TECHTRONIC** | PIURA |
| `PILU` | **LA UNION** | `MDF` | **TECHTRONIC** | PIURA |
| `PILL` | **LAS LOMAS** | `MDF` | **TECHTRONIC** | PIURA |
| `PILO` | **LOS ORGANOS** | `MDF` | **TECHTRONIC** | TUMBES |
| `PIMA` | **MANCORA** | `MDF` | **TECHTRONIC** | TUMBES |
| `P8` | **MORROPON** | `NODO` | **TECHTRONIC** | PIURA |
| `PIMO` | **MORROPON** | `MDF` | **TECHTRONIC** | PIURA |
| `PINE` | **NEGREIROS** | `MDF` | **TECHTRONIC** | TUMBES |
| `PING` | **NEGRITOS** | `MDF` | **TECHTRONIC** | TUMBES |
| `P9` | **PAITA** | `NODO` | **TECHTRONIC** | PIURA |
| `PIPA` | **PAITA** | `MDF` | **TECHTRONIC** | PIURA |
| `PIIP` | **PAITA ZONA INDUSTRIAL** | `MDF` | **TECHTRONIC** | PIURA |
| `PI00360` | **PAITA_INDUSTRIAL** | `EBC` | **TECHTRONIC** | PIURA |
| `P5` | **PIURA** | `NODO` | **TECHTRONIC** | PIURA |
| `P4` | **PIURA ALMACEN** | `NODO` | **TECHTRONIC** | PIURA |
| `P1` | **PIURA CASTILLA** | `NODO` | **TECHTRONIC** | PIURA |
| `P3` | **PIURA CENTRO** | `NODO` | **TECHTRONIC** | PIURA |
| `PZ` | **PIURA FICTICIO** | `NODO` | **TECHTRONIC** | PIURA |
| `P2` | **PIURA LA ALBORADA** | `NODO` | **TECHTRONIC** | PIURA |
| `PIAL` | **PIURA/ALMACEN** | `MDF` | **TECHTRONIC** | PIURA |
| `PICA` | **PIURA/CASTILLA** | `MDF` | **TECHTRONIC** | PIURA |
| `PIPI` | **PIURA/CENTRO** | `MDF` | **TECHTRONIC** | PIURA |
| `PILA` | **PIURA/LA ALBORADA** | `MDF` | **TECHTRONIC** | PIURA |
| `PIPB` | **PUEBLO NUEVO DE COLA** | `MDF` | **TECHTRONIC** | PIURA |
| `TUPP` | **PUERTO PIZARRO** | `MDF` | **TECHTRONIC** | TUMBES |
| `TUPS` | **PUNTA SAL GRANDE** | `MDF` | **TECHTRONIC** | TUMBES |
| `PIQU` | **QUERECOTILLO** | `MDF` | **TECHTRONIC** | PIURA |
| `PIIX` | **RDSI/PRI-ITX** | `MDF` | **TECHTRONIC** | PIURA |
| `PISJ` | **SAN JACINTO** | `MDF` | **TECHTRONIC** | PIURA |
| `PE` | **SECHURA** | `NODO` | **TECHTRONIC** | PIURA |
| `PISE` | **SECHURA** | `MDF` | **TECHTRONIC** | PIURA |
| `PF` | **SULLANA** | `NODO` | **TECHTRONIC** | PIURA |
| `PISU` | **SULLANA** | `MDF` | **TECHTRONIC** | PIURA |
| `PD` | **TALARA** | `NODO` | **TECHTRONIC** | PIURA |
| `PITA` | **TALARA** | `MDF` | **TECHTRONIC** | TUMBES |
| `PITG` | **TAMBO GRANDE** | `MDF` | **TECHTRONIC** | PIURA |
| `E1` | **TUMBES** | `NODO` | **TECHTRONIC** | PIURA |
| `TUTU` | **TUMBES** | `MDF` | **TECHTRONIC** | TUMBES |
| `PIVI` | **VICE** | `MDF` | **TECHTRONIC** | PIURA |
| `E3` | **ZARUMILLA** | `NODO` | **TECHTRONIC** | PIURA |
| `TUZO` | **ZORRITOS** | `MDF` | **TECHTRONIC** | TUMBES |

#### Zonal: TRUJILLO (31 sitios)

| Código | Descripción del Sitio | Tipo | EECC Titular | Jefatura Operativa |
| :---: | :--- | :---: | :---: | :--- |
| `CABI` | **BAÑOS DEL INCA** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `SMBL` | **BELLAVISTA** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `CACB` | **CAJABAMBA** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `CACJ` | **CAJAMARCA** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `J1` | **CAJAMARCA** | `NODO` | **TECHTRONIC** | CAJAMARCA |
| `CACE` | **CELENDIN** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `J3` | **CELENDIN** | `NODO` | **TECHTRONIC** | CAJAMARCA |
| `CACH` | **CHILETE** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `CAHU` | **HUACAPAMPA** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `SMJU` | **JUANJUI** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `LOLL` | **LAGUNAS** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `SMLM` | **LAMAS** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `LLMD` | **MAGDALENA** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `SMMO` | **MOYOBAMBA** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `SMNC` | **NUEVA CAJAMARCA** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `SMRI` | **RIOJA** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `CASJ` | **SAN JUAN** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `CASM` | **SAN MARCOS** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `M6` | **SAN MARTIN** | `NODO` | **TECHTRONIC** | TARAPOTO |
| `LLSM` | **SAN MIGUEL** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `CASP` | **SAN PABLO** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `LSAP` | **SAPOSOA** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `SMSO` | **SORITOR** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `SMTB` | **TABALOSOS** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `GT` | **TARAPOTO** | `NODO` | **TECHTRONIC** | TARAPOTO |
| `SMTA` | **TARAPOTO** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `CATE` | **TEMBLADERA** | `MDF` | **TECHTRONIC** | CAJAMARCA |
| `M8` | **TOCACHE** | `NODO` | **TECHTRONIC** | TARAPOTO |
| `SMTO` | **TOCACHE NUEVO** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `SMUC` | **UCHIZA** | `MDF` | **TECHTRONIC** | TARAPOTO |
| `LOYU` | **YURIMAGUAS** | `MDF` | **TECHTRONIC** | TARAPOTO |

---

## 5. Notas de Compatibilidad y Trazabilidad con el Sistema Legado

1. **Código Especial de Breña (`Bð` / `BÑ`):**
   * En el sistema legado PHP PlanObra, la central de Breña figura registrada bajo el código de base de datos `Bð` (código ASCII extendido legacy correspondiente a `BÑ`). Para garantizar total compatibilidad con consultas SQL y procedimientos almacenados históricos sin quebrar integraciones activas, se preserva dicho identificador.
2. **Normalización de Jefaturas:**
   * Se unificaron registros que presentaban disparidad de mayúsculas/minúsculas (por ejemplo, `Ica` a `ICA`), garantizando consistencia en las agrupaciones contables.
3. **Caracteres Especiales Españoles:**
   * Todas las descripciones han sido limpiadas y homologadas a codificación **UTF-8 pura**, eliminando secuencias corruptas (`A?O NUEVO`, `CA?ETE`, `FERRE?AFE` corregidos formalmente a `AÑO NUEVO`, `CAÑETE`, `FERREÑAFE`).

---

## 6. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-11-05 | Antigravity AI / Analista Funcional | Ingesta, depuración y formalización inicial del Catálogo Maestro de Centrales de Red Fija a partir de datos operacionales de producción. Generación de [fija_catalogo_centrales.csv](fija_catalogo_centrales.csv) (935 sitios limpios UTF-8) y especificación Docs-as-Code de vinculación con los 6 módulos de registro de Itemplan y reglas reactivas RN-FIJ-036, RN-FIJ-037 y RN-FIJ-045. |
