---
id: HU-FIJ-012
title: "Georreferenciacion WGS84, Geocercado Bounding Box Peru y Deteccion Espacial de Central por Proximidad"
epic: Dominio Fija / Gestion de Obras (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-CONSULTA-OBRAS"
bounded_context: gestion_obras
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-011
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-035
status: Draft
priority: Critical
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-011
  - HU-FIJ-013
  - HU-FIJ-014
---

# [INPUT BRIEF AVANZADO] HU-FIJ-012: Georreferenciacion WGS84, Geocercado Bounding Box Peru y Deteccion de Central por Proximidad

> **Estado del Documento:** Borrador Funcional - Auditado
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)
> **Fecha de Ingesta:** 2026-09-14
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestion Integratel -> Registro de Itemplan
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_individual_itemplan.md`
> **Leyenda de Auditoria:**
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde analisis del sistema legacy.
> - ⚠ **[FALTA AGREGAR / POR DEFINIR]:** Contrato REST/OpenAPI target pendiente de definicion tecnica.

---

## 1. Identificacion del Requerimiento

- **Codigo / ID de Historia:** `HU-FIJ-012` ✅ **[Dato Entregado]**
- **Titulo:** Georreferenciacion WGS84, Geocercado Bounding Box Peru y Deteccion Espacial de Central por Proximidad ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean ✅ **[Dato Entregado]**
- **Modulo Funcional:** HubLean -> Gestion Integratel -> Registro Obra -> Componente de Geolocalizacion ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Gestor de Obra / Gestor OO.PP ✅ **[Dato Entregado]**
- **Accion / Necesidad (Quiero):** Ubicar el punto exacto de intervencion de la obra en un mapa interactivo, capturar las coordenadas geograficas en formato decimal WGS84 con validacion de que el punto este dentro del territorio nacional del Peru, y recibir la sugerencia automatica de la Central telefonica (MDF) mas cercana al punto seleccionado ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Garantizar la geolocalizacion correcta y dentro del territorio peruano de cada Itemplan registrado, eliminando errores de coordenadas fuera del area operativa de Integratel y acelerando la seleccion de la Central mas adecuada al punto de intervencion ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo

- **Contexto (✅ Entregado):** La captura de coordenadas es obligatoria para todos los Itemplans de Red Fija que requieran asociacion geografica. El sistema provee un mapa interactivo con capa satelital y vectorial, una caja de busqueda de direcciones, y un marcador arrastrable. Al colocar el marcador, el sistema valida automaticamente si el punto esta dentro de los limites del Peru y ejecuta la busqueda de la Central mas cercana.
- **Paso previo (✅ Entregado):** El gestor ha completado la seleccion de Proyecto y Subproyecto con cupo disponible en `HU-FIJ-011`.
- **Paso posterior (✅ Entregado):** Con las coordenadas validadas y la Central detectada por proximidad, el gestor avanza a la cascada territorial (`HU-FIJ-013`) donde la Central preseleccionada desencadena la asignacion de Zonal, Jefatura y EECC.

---

## 3. Comportamiento del Componente de Mapa y Captura de Coordenadas

### 3.1 Componente de Mapa Interactivo

| Control / Evento | Comportamiento Funcional | Estado |
| :--- | :--- | :--- |
| **Mapa Interactivo - Vista Satelital** | El mapa se inicializa en vista satelital con capa de imagenes aereas de alta resolucion. El gestor puede alternar entre vista satelital y vista vectorial (calles) mediante el control de tipo de mapa. | ✅ **[Dato Entregado]** |
| **Mapa Interactivo - Vista Vectorial** | Vista alternativa de calles, nombres de vias y topografia para facilitar la ubicacion en zonas sin buena cobertura de imagen satelital. | ✅ **[Dato Entregado]** |
| **Caja de Busqueda de Direcciones** | Campo de texto superpuesto en el mapa que permite buscar una direccion o nombre de lugar. Al seleccionar un resultado de busqueda, el mapa centra la vista en el punto correspondiente y posiciona el marcador sobre el. | ✅ **[Dato Entregado]** |
| **Marcador Arrastrable** | Icono de pin posicionable mediante clic en el mapa o mediante arrastre (`drag`). Al soltar el marcador en una nueva posicion, el sistema dispara automaticamente: (1) captura de las coordenadas del nuevo punto; (2) validacion de Bounding Box; (3) busqueda de Central mas cercana. | ✅ **[Dato Entregado]** |
| **Clic en el Mapa** | Evento equivalente al arrastre del marcador: al hacer clic en cualquier punto del mapa, el marcador se reposiciona en ese punto y se disparan los mismos tres eventos automaticos. | ✅ **[Dato Entregado]** |

### 3.2 Captura de Coordenadas WGS84

| Campo | Tipo de Control | Obligatorio | Comportamiento Funcional | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Longitud (Coordenada X)** | Campo numerico decimal | **Si** | Captura la longitud geografica en formato decimal WGS84. Precision de hasta 15 decimales. Rango valido dentro del Peru: `-81.330000` a `-68.650000`. Puede completarse por interaccion con el mapa (clic o arrastre del marcador) o por entrada directa del teclado. | ✅ **[Dato Entregado]** |
| **Latitud (Coordenada Y)** | Campo numerico decimal | **Si** | Captura la latitud geografica en formato decimal WGS84. Precision de hasta 15 decimales. Rango valido dentro del Peru: `-18.350000` a `-0.038000`. Puede completarse por interaccion con el mapa o por entrada directa del teclado. | ✅ **[Dato Entregado]** |
| **Entrada Manual** | Mecanismo de actualizacion | No | Si el gestor ingresa coordenadas directamente en los campos de texto (sin usar el mapa), el sistema actualiza la posicion del marcador en el mapa en tiempo real y ejecuta la validacion de Bounding Box y la busqueda de Central cercana. | ✅ **[Dato Entregado]** |

### 3.3 Geocercado Bounding Box Peru (RN-FIJ-035)

| Evento / Estado | Comportamiento Funcional | Estado |
| :--- | :--- | :--- |
| **Validacion de Latitud** | El sistema verifica que la Latitud (Y) se encuentre dentro del rango `-18.350000` a `-0.038000`. Si el valor esta fuera de este rango, se rechaza el avance. | ✅ **[Dato Entregado]** |
| **Validacion de Longitud** | El sistema verifica que la Longitud (X) se encuentre dentro del rango `-81.330000` a `-68.650000`. Si el valor esta fuera de este rango, se rechaza el avance. | ✅ **[Dato Entregado]** |
| **Punto DENTRO del Bounding Box** | Ambas coordenadas validas: el sistema permite continuar con la deteccion de Central cercana y el avance al siguiente paso del formulario. | ✅ **[Dato Entregado]** |
| **Punto FUERA del Bounding Box** | Se muestra inmediatamente el error `MSG-FIJ-035`: "Las coordenadas geograficas se encuentran fuera de los limites del territorio nacional del Peru. Verifique los valores de Latitud (entre -18.350000 y -0.038000) y Longitud (entre -81.330000 y -68.650000)." El boton de avance queda bloqueado hasta que el gestor corrija la posicion. | ✅ **[Dato Entregado]** |
| **Momento de la Validacion** | La validacion se ejecuta: (1) al soltar el marcador en el mapa; (2) al hacer clic en el mapa; (3) al salir del campo de Latitud o Longitud ingresados manualmente (evento `blur`); (4) al intentar confirmar el formulario final. | ✅ **[Dato Entregado]** |

### 3.4 Deteccion Automatica de Central por Proximidad

| Evento / Control | Comportamiento Funcional | Estado |
| :--- | :--- | :--- |
| **Disparo de la deteccion** | Inmediatamente despues de capturar las coordenadas validas (dentro del Bounding Box), el sistema ejecuta la busqueda de la Central telefonica (MDF) mas cercana al punto geografico indicado. | ✅ **[Dato Entregado]** |
| **Algoritmo de proximidad** | El sistema calcula la distancia euclidiana entre el punto seleccionado y las coordenadas de cada Central del catalogo paquetizado activo, seleccionando la Central con menor distancia al punto. | ✅ **[Dato Entregado]** |
| **Autoseleccion de Central** | La Central mas cercana se autoselecciona en el selector de Central del formulario. Este evento a su vez dispara la cascada territorial definida en `HU-FIJ-013` (asignacion de Zonal, Jefatura y EECC). | ✅ **[Dato Entregado]** |
| **Cambio manual de Central** | El gestor puede reemplazar la Central autoseleccionada por cualquier otra del catalogo activo mediante el selector desplegable. El cambio de Central dispara nuevamente la cascada territorial de `HU-FIJ-013`. | ✅ **[Dato Entregado]** |
| **Marcadores de Centrales en Mapa** | El mapa puede mostrar puntos de referencia de las Centrales del catalogo cargado via GeoJSON, permitiendo al gestor visualizar la red de centrales y el punto de intervencion de forma conjunta. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio y Validaciones

| Codigo | Nombre | Condicion Funcional | Estado |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | Autenticacion RBAC / JWT | Solo los perfiles `GESTOR`, `GESTOR DE OBRA` y `GESTOR OO.PP` pueden interactuar con el componente de geolocalizacion. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-035`** | Geocercado Bounding Box Peru WGS84 | Las coordenadas decimales WGS84 del punto de intervencion deben cumplir: Latitud en `[-18.350000, -0.038000]` y Longitud en `[-81.330000, -68.650000]`. Cualquier punto fuera de este rectangulo geografico genera `MSG-FIJ-035` y bloquea el avance. La validacion opera tanto en la capa de presentacion como en la capa de servidor antes de cualquier persistencia. | ✅ **[Dato Entregado]** |

---

## 5. Mensajeria del Sistema

| Codigo | Tipo | Texto Oficial | Condicion de Disparo |
| :--- | :--- | :--- | :--- |
| `MSG-FIJ-035` | Error / Bloqueante | "Las coordenadas geograficas se encuentran fuera de los limites del territorio nacional del Peru. Verifique los valores de Latitud (entre -18.350000 y -0.038000) y Longitud (entre -81.330000 y -68.650000)." | Latitud o Longitud fuera del Bounding Box Peru. |

---

## 6. Fuera de Alcance de esta Historia

- La seleccion de Proyecto, Subproyecto y control de cupos se especifican en `HU-FIJ-011`.
- La cascada Central -> Zonal -> EECC y la nomenclatura del plan se especifican en `HU-FIJ-013`.
- La formalizacion de la obra (sustento, codigo de Itemplan, bifurcacion de estados) se especifica en `HU-FIJ-014`.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @gestion_obras
Característica: Georreferenciación WGS84, Bounding Box Perú y Detección de Central por Proximidad

  @smoke @happy_path
  Escenario: Captura válida de coordenadas y autoselección de Central cercana
    Dado que el gestor sitúa el marcador en el mapa interactivo en una ubicación válida
    Cuando el punto registra una latitud de "-12.083308" y una longitud de "-77.031438"
    Entonces el sistema valida que las coordenadas se encuentran dentro del Bounding Box Perú
    Y ejecuta el cálculo espacial autoseleccionando la Central telefónica MDF más cercana en el formulario

  @validation @negative
  Escenario: Bloqueo por coordenadas geográficas fuera de los límites nacionales
    Dado que el gestor sitúa el marcador o ingresa manualmente coordenadas fuera de Perú
    Cuando registra una latitud de "-22.500000" o una longitud de "-65.000000"
    Entonces el sistema interrumpe el registro
    Y muestra la alerta de error bloqueante MSG-FIJ-035 impidiendo avanzar al siguiente paso
```

---

## 8. Auditoria de Brechas

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Endpoint REST target `GET /api/v1/fija/centrales/cercana?lat={lat}&lon={lon}` - algoritmo de proximidad y esquema de respuesta pendiente de definicion en CoE de Gobierno API.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Endpoint REST target o recurso GeoJSON `GET /api/v1/fija/centrales/geojson` - estructura del FeatureCollection de centrales activas pendiente.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Clave de API de Google Maps para entorno de produccion AWS - gestion en CoE de Seguridad / AWS Secrets Manager.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Validacion de Bounding Box en la capa de servidor (Spring Boot 3) - endpoint de confirmacion final `POST /api/v1/fija/itemplans` debe re-validar las coordenadas antes de persistir.

---

## 9. Referencias y Trazabilidad

- **Flujo de Proceso:** `02_contexto/flujos/fija/registro_individual_itemplan.md` (FLUJO-FIJ-REGISTRO-INDIVIDUAL, Fase 2 y Fase 5)
- **Reglas:** `01_glosario/reglas_negocio/fija.md` (RN-FIJ-035)
- **Mensajes:** `01_glosario/dominios/fija.md` (MSG-FIJ-035)
- **Matriz de Dominio:** `02_contexto/matrices/matriz_fija.csv` (Fila 12)
- **Macro-Proceso:** `PO-001`
- **Figma / UX:** ⚠️ `[FALTA AGREGAR / POR DEFINIR]`
