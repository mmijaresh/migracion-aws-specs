---
id: HU-FIJ-012
title: "Georreferenciación WGS84, Geocercado Bounding Box Perú y Detección Espacial de Central"
domain: fija
bounded_context: gestion_obras
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-011
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-035
status: DoR_Ready
last_updated: 2026-09-17
parent_epic: PO-001
---

# HU-FIJ-012 — Georreferenciación WGS84, Geocercado Bounding Box Perú y Detección Espacial de Central

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Gestor de Obra / Gestor OO.PP** quiero ubicar el punto de intervención en un mapa interactivo, capturar coordenadas WGS84 con validación de geocercado del territorio peruano y autodetectar la Central telefónica (MDF) más cercana por proximidad espacial para garantizar la geolocalización correcta de la obra y acelerar la asignación territorial.

---

## Sección 2: Especificación Funcional

### Parámetros de Georreferenciación y Bounding Box

| Parámetro | Rango Válido WGS84 | Comportamiento en Interfaz |
| :--- | :--- | :--- |
| **Latitud (Y)** | `-18.350000` a `-0.038000` | Captura decimal de hasta 15 dígitos. Si está fuera, emite `MSG-FIJ-035` |
| **Longitud (X)** | `-81.330000` a `-68.650000` | Captura decimal de hasta 15 dígitos. Si está fuera, emite `MSG-FIJ-035` |
| **Detección de Central** | Cálculo Euclidiano | Autoselecciona la Central más cercana dentro del catálogo paquetizado activo |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Perfiles autorizados: GESTOR, GESTOR DE OBRA, GESTOR OO.PP |
| `RN-FIJ-035` | Geocercado Bounding Box Perú | Coordenadas obligatorias dentro de los límites territoriales peruanos |

---

## Sección 4: Mensajería

- `MSG-FIJ-035`: "Las coordenadas geograficas se encuentran fuera de los limites del territorio nacional del Peru. Verifique los valores de Latitud (entre -18.350000 y -0.038000) y Longitud (entre -81.330000 y -68.650000)."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-012 @smoke @happy_path
Escenario: Georreferenciación válida y autodetección de Central
  Dado que el gestor ubica el pin en el mapa en (-12.046374, -77.042793) [Lima]
  Cuando el sistema valida el Bounding Box Perú (RN-FIJ-035)
  Entonces acepta las coordenadas WGS84
  Y autoselecciona la Central telefónica MDF más cercana habilitando la cascada territorial

@HU-FIJ-012 @negative
Escenario: Rechazo de coordenadas fuera de los límites de Perú
  Dado que el gestor ingresa coordenadas en el océano o fuera del país (-25.000000, -85.000000)
  Cuando el sistema ejecuta la validación de geocercado
  Entonces bloquea el avance y despliega el mensaje MSG-FIJ-035 (RN-FIJ-035)
```
