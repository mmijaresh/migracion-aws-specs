---
id: HU-FIJ-003
title: "Especificación Funcional: Configuración de Parámetros de Ingeniería y Catálogo de 28 Estaciones"
domain: fija
bounded_context: mantenimiento_subproyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-010
  - RN-FIJ-011
  - RN-FIJ-016
  - RN-FIJ-021
  - RN-FIJ-027
  - RN-FIJ-028
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-003 — Especificación Funcional: Configuración de Parámetros de Ingeniería y Catálogo de 28 Estaciones

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Reportes → Mantenimiento → Subproyecto (Fija) → Modal Configuración (Tab 1: Parámetros de Ingeniería)

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Administrador de Red Fija  
**Quiero** Parametrizar de forma exhaustiva los atributos de ingeniería de red (tipo de planta, SLA de ejecución, unidad promotora, capa de red, factor de medición, costo unitario base de mano de obra, requerimiento de diseño técnico, nivel de complejidad de ingeniería y catálogo de 28 estaciones con candado de protección para estaciones con órdenes en curso)  
**Para** Gobernar de forma precisa las reglas de cotización de ingeniería, la obligatoriedad de expedientes técnicos (KMZ, Postes, CTO, EBC) y evitar la desconfiguración accidental de estaciones que poseen órdenes de compra en ejecución física en campo.

---

## 2. Descripción del Requerimiento

### 2.1 Controles de Ingeniería del Tab 1: "Datos del Sub-Proyecto"

| Campo en Pantalla | Tipo UI | ¿Obligatorio? | Opciones y Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Proyecto** | Selector relacional | Sí | Vincula al proyecto padre activo |
| **Subproyecto** | Input texto | Sí | Nombre oficial sanitizado y normalizado (`RN-FIJ-021`) |
| **Tipo Planta** | Select cerrado | Sí | `PLANTA INTERNA` / `PLANTA EXTERNA` |
| **Tiempo (SLA)** | Select cerrado | Sí | `30 days` / `60 days` / `90 days` / `180 days` |
| **Promotor** | Select cerrado | Sí | 10 promotores: `TECNOLOGÍA`, `B2B`, `MAYORISTA`, `CONCESION`, `HFC`, `PLANIFICACION`, `TRANSPORTE`, `FITEL`, `ADMINISTRACION`, `STC` |
| **¿Realiza Diseño?** | Switch (SÍ/NO) | Sí | Si es SÍ, activa la exigencia de expediente técnico KMZ, Postes, CTO y EBC (`RN-FIJ-010`) |
| **Tipo de Complejidad** | Select cerrado | Sí | 5 niveles: `MEDIA`, `ALTA`, `SIN DISEÑO`, `GENÉRICO`, `BAJA`. Inyecta baremos (`RN-FIJ-028`) |
| **Capa de Red** | Select cerrado | Sí | 11 capas: `CALIDAD Y ACCESO FIJO`, `FIJA`, `MOVIL`, `OBRA PUBLICA`, `PLANTA EXTERNA`, `REDES IP`, `SISTEMAS`, `TRANSPORTE`, `APAGADO`, `O&M`, `CALIDAD CORE Y BACKHAUL` |
| **Factor de Medición** | Select cerrado | Sí | `UIP`, `TROBA`, `CTO`, `OBRA`, `DEPARTAMENTO`, `SIN FACTOR DE MEDICION` |
| **Costo Unitario MO** | Campo numérico | Sí | Tarifa base para valorización de mano de obra |
| **Estaciones** | Multiselect Chips | Sí | Selección de las estaciones del catálogo oficial de 28 con candado de desvinculación |

### 2.2 Catálogo Oficial de 28 Estaciones

| # | Código Estación | Nombre de Estación | Alcance Funcional en Red Fija |
| :---: | :--- | :--- | :--- |
| 1 | `DISEÑO` | Diseño | Planos de detalle, KMZ y expediente constructivo |
| 2 | `COAXIAL` | Coaxial | Tendido y distribución coaxial HFC |
| 3 | `OC COAXIAL` | OC Coaxial | Emisión de órdenes de compra coaxial |
| 4 | `FUENTE` | Fuente | Suministro y fuentes de poder |
| 5 | `FO` | Fibra Óptica | Tendido de cable óptico troncal/acceso |
| 6 | `OC FO` | OC FO | Emisión de órdenes de compra fibra óptica |
| 7 | `ENERGIA` | Energía | Acometidas eléctricas y fuerza |
| 8 | `MULTIPAR` | Multipar | Cobre tradicional y pares de dispersión |
| 9 | `INST. TROBA` | Instalación Troba | Montaje de gabinete y armario de troba |
| 10 | `INTEGRACION TROBA`| Integración Troba | Puesta en servicio lógica hacia la cabecera |
| 11 | `PIN` | Planta Interna | Equipamiento dentro de central o POP |
| 12 | `PART. OPTICA` | Partición Óptica | Splitters y módulos de dispersión FTTH |
| 13 | `UM` | Última Milla | Acometida final de dispersión hacia predio |
| 14 | `AT. CLIENTE` | Atención a Cliente | Trabajos en predio y entrega de servicio |
| 15 | `FO_ALIM` | FO Alimentación | Red troncal primaria de fibra |
| 16 | `FO_DIST` | FO Distribución | Red de distribución secundaria hacia cajas |
| 17 | `ODF` | ODF | Bastidor distribuidor de fibra en nodo |
| 18 | `RETIRO_CABLE` | Retiro de Cable | Desmontaje de planta en desuso |
| 19 | `RUTA FO` | Ruta FO | Segmento físico de canalización de fibra |
| 20 | `LICENCIA` | Licencia | Permisos de interferencia de vía y municipalidad (`RN-FIJ-028`) |
| 21 | `ADICIONALES_EXTRA`| Adicionales Extra | Partidas fuera de baremo estándar |
| 22 | `MANTENIMIENTO` | Mantenimiento | Conservación de red y reparaciones |
| 23 | `RUTA COAX` | Ruta Coaxial | Segmento de canalización coaxial |
| 24 | `TRANSPORTE` | Transporte | Enlaces de alta capacidad DWDM/SDH/IP |
| 25 | `POSTE` | Poste | Postería y apoyos de tendido aéreo |
| 26 | `INFRAESTRUCTURA` | Infraestructura | Cámaras subterráneas, canalizaciones civiles |
| 27 | `SIN TAPA` | Sin Tapa | Seguridad pública en cámaras |
| 28 | `TAPA DAÑADA` | Tapa Dañada | Reparación de tapas averiadas |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Gestores y Administradores de Red Fija autorizados |
| `RN-FIJ-010` | Hitos Planta Externa | Planta Externa con Diseño SÍ exige obligatoriamente KMZ, Postes, CTO, EBC |
| `RN-FIJ-011` | Flujo Directo PIN | Planta Interna opera sin licencias viales de interferencia |
| `RN-FIJ-027` | Candado de Estaciones | Prohibido remover estación si existen obras con más de 1 orden de compra (PO) |
| `RN-FIJ-028` | Actividades Automáticas | Complejidad y estación LICENCIA inyectan partidas de ingeniería y licencias |

---

## 4. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor accede a edición de Subproyecto"]) --> SelectTab1["Selecciona Tab 1: Parámetros de Ingeniería"]
    SelectTab1 --> FillBasics["Ingresa Tipo Planta, SLA, Promotor, Capa y Factor"]
    FillBasics --> SwitchDiseno{"¿Realiza Diseño?"}
    SwitchDiseno -- "SÍ" --> SetDisenoReq["Activa requerimiento de expedientes técnicos KMZ y postes (RN-FIJ-010)"]
    SwitchDiseno -- "NO" --> SkipDiseno["Opera sin requerimiento de diseño previo"]
    SetDisenoReq --> SelectEstaciones["Selecciona estaciones del catálogo de 28"]
    SkipDiseno --> SelectEstaciones
    SelectEstaciones --> CheckRemoved{"¿Remueve alguna estación preexistente?"}
    CheckRemoved -- "No" --> SaveConfig["Guarda configuración y aplica inyección automática (RN-FIJ-028)"]
    CheckRemoved -- "Sí" --> CheckActivePOs{"¿Estación tiene órdenes de compra activas?"}
    CheckActivePOs -- "Sí" --> BlockSave["Bloquea guardado: MSG-FIJ-027 (RN-FIJ-027)"]
    CheckActivePOs -- "No" --> SaveConfig
    SaveConfig --> End(["🔴 Configuración técnica aplicada exitosamente"])
    BlockSave --> End
```

---

## 5. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-003 @smoke
Escenario: Configuración y guardado de parámetros de ingeniería con estaciones válidas
  Dado que el gestor ingresa al Tab 1 del subproyecto "FTTH LIMA SUR"
  Cuando selecciona Tipo Planta "PLANTA EXTERNA", SLA "60 days", Promotor "TECNOLOGÍA"
  Y activa "¿Realiza Diseño?" en SÍ con Complejidad "ALTA"
  Y selecciona las estaciones "DISEÑO", "FO", "LICENCIA" e "INFRAESTRUCTURA"
  Y presiona "Guardar"
  Entonces el sistema registra los parámetros técnicos
  Y asocia automáticamente el paquete de actividades de ingeniería y licencias (RN-FIJ-028)

@HU-FIJ-003 @negative
Escenario: Bloqueo de desvinculación de estación con POs asociadas (Candado de protección)
  Dado un subproyecto que tiene asociada la estación "DISEÑO"
  Y existen obras vinculadas a dicha estación con órdenes de compra generadas
  Cuando el gestor desmarca la estación "DISEÑO" y presiona "Guardar"
  Entonces el sistema cancela la operación y muestra el mensaje MSG-FIJ-027 (RN-FIJ-027)
```
