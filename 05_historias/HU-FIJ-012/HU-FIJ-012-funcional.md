---
id: HU-FIJ-012
title: "Especificación Funcional: Georreferenciación WGS84, Geocercado Bounding Box Perú y Detección de Central"
domain: fija
bounded_context: gestion_obras
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-035
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-012 — Especificación Funcional: Georreferenciación WGS84 y Geocercado Perú

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Gestión Integratel → Registro Obra → Componente de Geolocalización

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Gestor de Obra / Gestor OO.PP  
**Quiero** Ubicar el punto exacto de intervención de la obra en un mapa interactivo, capturar las coordenadas geográficas en formato decimal WGS84 con validación de que el punto esté dentro del territorio nacional del Perú, y recibir la sugerencia automática de la Central telefónica (MDF) más cercana al punto seleccionado  
**Para** Garantizar la geolocalización correcta y dentro del territorio peruano de cada Itemplan registrado, eliminando errores de coordenadas fuera del área operativa de Integratel y acelerando la selección de la Central más adecuada al punto de intervención.

---

## 2. Descripción del Requerimiento

### 2.1 Componente de Mapa Interactivo
- **Capas Visuales:** Satelital y Vectorial (calles y manzanas).
- **Buscador de Direcciones:** Geocodificación directa con reposicionamiento de pin.
- **Marcador Arrastrable (`Draggable Pin`):** Al mover el marcador o hacer clic en el mapa, se capturan las coordenadas y se ejecutan las validaciones espaciales.

### 2.2 Geocercado Bounding Box Perú (`RN-FIJ-035`)

| Coordenada | Rango Decimal Permitido | Error Fuera de Rango |
| :--- | :--- | :--- |
| **Latitud (Y)** | `[-18.350000, -0.038000]` | `MSG-FIJ-035`: Coordenadas fuera de los límites de Perú |
| **Longitud (X)** | `[-81.330000, -68.650000]` | `MSG-FIJ-035`: Coordenadas fuera de los límites de Perú |

### 2.3 Detección Automática de Central por Proximidad
- Tras validar que las coordenadas caen dentro del Bounding Box de Perú, el motor espacial calcula la distancia contra las centrales activas del catálogo paquetizado.
- Autoselecciona la central telefónica más cercana, la cual dispara la cascada territorial de la siguiente fase (`HU-FIJ-013`).

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Perfiles GESTOR, GESTOR DE OBRA, GESTOR OO.PP |
| `RN-FIJ-035` | Geocercado Bounding Box Perú | Toda obra debe ubicarse dentro del rectángulo geográfico de Perú en WGS84 |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-035` | Error / Bloqueante | "Las coordenadas geograficas se encuentran fuera de los limites del territorio nacional del Peru. Verifique los valores de Latitud (entre -18.350000 y -0.038000) y Longitud (entre -81.330000 y -68.650000)." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor interactúa con el mapa o ingresa coordenadas"]) --> PinDrop["Coloca marcador en mapa o escribe Lat/Long"]
    PinDrop --> CheckBoundingBox{"¿Coordenadas dentro de Bounding Box Perú?"}
    CheckBoundingBox -- "NO" --> ShowGeoErr["Bloquea avance: MSG-FIJ-035 (RN-FIJ-035)"]
    CheckBoundingBox -- "SÍ" --> CalcDistance["Calcula distancias a centrales telefónicas MDF"]
    CalcDistance --> PickClosest["Autoselecciona la Central más cercana"]
    PickClosest --> TriggerCascade["Dispara cascada territorial Zonal y EECC (HU-FIJ-013)"]
    TriggerCascade --> End(["🔴 Coordenadas y Central asociadas"])
    ShowGeoErr --> End
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-012 @smoke @happy_path
Escenario: Georreferenciación exitosa y selección de Central cercana
  Dado que el gestor sitúa el marcador en el mapa en (-12.0864, -77.0325) [Lince, Lima]
  Cuando el sistema valida el geocercado Bounding Box Perú
  Entonces acepta las coordenadas en formato WGS84
  Y autoselecciona la central telefónica "CENTRAL LINCE" por proximidad espacial

@HU-FIJ-012 @validation @negative
Escenario: Bloqueo de coordenadas fuera del territorio nacional
  Dado que el gestor ingresa manualmente una latitud de 10.500000 (fuera de Perú)
  Cuando el sistema procesa el evento de cambio
  Entonces interrumpe el flujo emitiendo el mensaje de error bloqueante MSG-FIJ-035 (RN-FIJ-035)
```
