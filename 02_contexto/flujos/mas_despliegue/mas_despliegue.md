---
flow_id: FLU-MAS-001
name: Flujo de Proceso: +Despliegue
domain: mas_despliegue
application: HubLean
version: 1.0.0
status: APROBADO
participants:
  - Integratel
  - Empresa Colaboradora
  - HubLean
  - GETEC
  - Firmantes
---

# Flujo de Proceso: +Despliegue

> **Identificador del Flujo:** `FLU-MAS-001`  
> **Dominio de Negocio:** `mas_despliegue`  
> **Sistema Orquestador:** `HubLean`  
> **Fuente Original:** Archivo Bizagi BPMN / `f605ecad-4812-4126-a0f9-259565ac5ed1.diag`

---

## 1. Propósito y Alcance del Proceso
Orquestación masiva y ejecución de campañas de despliegue de cobertura a gran escala, integrando cotización de lotes, emisión masiva de OCs, ejecución paralela de EECC y firma digital de actas.

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_HubLean ["Actor: HubLean"]
        Gat__26a85f{"❓ Decisión"}
        Gat__ff4802{"❓ Decisión"}
        Tas_GeneracinSol_6cfc0e["📋 Generación Solicitud de Edición OC"]
        Tas_Edicin_d0b010{"❓ ¿Edición?"}
        Tas_GeneracinSol_ad2b76["📋 Generación Solicitud de Creación OC"]
        Tas_GeneracinSol_1efc60["📋 Generación Solicitud de Certificación OC"]
    end

    subgraph sub_Integratel ["Actor: Integratel"]
        Tas_Validar_82690b{"❓ Validar"}
        Tas_ValidacindeL_8e4aa8["📋 Validación de Liquidación"]
        Tas_RegistrodeIt_7fe0b5["📋 Registro de Itemplan"]
        Sta__a4937c(["🟢 Inicio"])
        Tas_Validar_7e04c7{"❓ Validar"}
        Tas_ValidacindeC_d2b1f0["📋 Validación de Cotización"]
    end

    subgraph sub_EmpresaColaboradora ["Actor: Empresa Colaboradora"]
        Tas_Liquidacinde_493685["📋 Liquidación de Obra"]
        Tas_CotizacindeI_98f9e0["📋 Cotización de Itemplan"]
        Tas_EjecucindeOb_013cb1["📋 Ejecución de Obra"]
    end

    subgraph sub_GETEC ["Actor: GETEC"]
        Tas_AtencinSolic_de1166["📋 Atención Solicitud de Creación OC"]
        Tas_AtencinSolic_1c6c02["📋 Atención Solicitud de Certificación OC"]
        End__f01c32(["🔴 Fin"])
        Tas_AtencinSolic_51c379["📋 Atención Solicitud de Edición OC"]
    end

    subgraph sub_Firmantes ["Actor: Firmantes"]
        Tas_Validar_c97341{"❓ Validar"}
        Tas_FirmadeActad_612358["📋 Firma de Acta de Certificación"]
    end

    %% Conexiones y Transiciones
    Tas_RegistrodeIt_7fe0b5 --> Tas_CotizacindeI_98f9e0
    Tas_Validar_7e04c7 -->|Aprobar| Tas_GeneracinSol_ad2b76
    Sta__a4937c --> Tas_RegistrodeIt_7fe0b5
    Tas_ValidacindeC_d2b1f0 -->|Rechazar| Tas_Validar_7e04c7
    Tas_GeneracinSol_ad2b76 --> Tas_AtencinSolic_de1166
    Tas_AtencinSolic_de1166 --> Tas_EjecucindeOb_013cb1
    Tas_GeneracinSol_6cfc0e --> Tas_AtencinSolic_51c379
    Tas_AtencinSolic_51c379 --> Gat__ff4802
    Gat__ff4802 --> Tas_AtencinSolic_1c6c02
    Tas_Validar_82690b -->|Rechazar| Tas_Liquidacinde_493685
    Tas_Edicin_d0b010 -->|Si| Gat__26a85f
    Gat__26a85f --> Tas_GeneracinSol_6cfc0e
    Gat__26a85f --> Tas_GeneracinSol_1efc60
    Tas_Edicin_d0b010 -->|No| Tas_GeneracinSol_1efc60
    Tas_AtencinSolic_1c6c02 --> End__f01c32
    Tas_CotizacindeI_98f9e0 --> Tas_ValidacindeC_d2b1f0
    Tas_Validar_7e04c7 --> Tas_CotizacindeI_98f9e0
    Tas_Liquidacinde_493685 --> Tas_ValidacindeL_8e4aa8
    Tas_ValidacindeL_8e4aa8 --> Tas_Validar_82690b
    Tas_Validar_82690b -->|Aprobar| Tas_Edicin_d0b010
    Tas_Validar_c97341 -->|Aprobar| Gat__ff4802
    Tas_GeneracinSol_1efc60 --> Tas_FirmadeActad_612358
    Tas_FirmadeActad_612358 --> Tas_Validar_c97341
    Tas_Validar_c97341 -->|Rechazar| Tas_ValidacindeL_8e4aa8
    Tas_EjecucindeOb_013cb1 --> Tas_Liquidacinde_493685
```

---

## 3. Matriz de Transiciones y Secuencia Operativa

| # Paso | Actor / Rol | Acción / Tarea Origen | Condición de Salida / Decisión | Acción / Estado Destino |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Integratel | `Registro de Itemplan` | Condición: **Secuencial** | Entrega a `Empresa Colaboradora`: `Cotización de Itemplan` |
| 2 | Integratel | `Validar` | Condición: **Aprobar** | Entrega a `HubLean`: `Generación Solicitud de Creación OC` |
| 3 | Integratel | `Inicio` | Condición: **Secuencial** | Entrega a `Integratel`: `Registro de Itemplan` |
| 4 | Integratel | `Validación de Cotización` | Condición: **Rechazar** | Entrega a `Integratel`: `Validar` |
| 5 | HubLean | `Generación Solicitud de Creación OC` | Condición: **Secuencial** | Entrega a `GETEC`: `Atención Solicitud de Creación OC` |
| 6 | GETEC | `Atención Solicitud de Creación OC` | Condición: **Secuencial** | Entrega a `Empresa Colaboradora`: `Ejecución de Obra` |
| 7 | HubLean | `Generación Solicitud de Edición OC` | Condición: **Secuencial** | Entrega a `GETEC`: `Atención Solicitud de Edición OC` |
| 8 | GETEC | `Atención Solicitud de Edición OC` | Condición: **Secuencial** | Entrega a `HubLean`: `Decisión` |
| 9 | HubLean | `Decisión` | Condición: **Secuencial** | Entrega a `GETEC`: `Atención Solicitud de Certificación OC` |
| 10 | Integratel | `Validar` | Condición: **Rechazar** | Entrega a `Empresa Colaboradora`: `Liquidación de Obra` |
| 11 | HubLean | `¿Edición?` | Condición: **Si** | Entrega a `HubLean`: `Decisión` |
| 12 | HubLean | `Decisión` | Condición: **Secuencial** | Entrega a `HubLean`: `Generación Solicitud de Edición OC` |
| 13 | HubLean | `Decisión` | Condición: **Secuencial** | Entrega a `HubLean`: `Generación Solicitud de Certificación OC` |
| 14 | HubLean | `¿Edición?` | Condición: **No** | Entrega a `HubLean`: `Generación Solicitud de Certificación OC` |
| 15 | GETEC | `Atención Solicitud de Certificación OC` | Condición: **Secuencial** | Entrega a `GETEC`: `Fin` |
| 16 | Empresa Colaboradora | `Cotización de Itemplan` | Condición: **Secuencial** | Entrega a `Integratel`: `Validación de Cotización` |
| 17 | Integratel | `Validar` | Condición: **Secuencial** | Entrega a `Empresa Colaboradora`: `Cotización de Itemplan` |
| 18 | Empresa Colaboradora | `Liquidación de Obra` | Condición: **Secuencial** | Entrega a `Integratel`: `Validación de Liquidación` |
| 19 | Integratel | `Validación de Liquidación` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar` |
| 20 | Integratel | `Validar` | Condición: **Aprobar** | Entrega a `HubLean`: `¿Edición?` |
| 21 | Firmantes | `Validar` | Condición: **Aprobar** | Entrega a `HubLean`: `Decisión` |
| 22 | HubLean | `Generación Solicitud de Certificación OC` | Condición: **Secuencial** | Entrega a `Firmantes`: `Firma de Acta de Certificación` |
| 23 | Firmantes | `Firma de Acta de Certificación` | Condición: **Secuencial** | Entrega a `Firmantes`: `Validar` |
| 24 | Firmantes | `Validar` | Condición: **Rechazar** | Entrega a `Integratel`: `Validación de Liquidación` |
| 25 | Empresa Colaboradora | `Ejecución de Obra` | Condición: **Secuencial** | Entrega a `Empresa Colaboradora`: `Liquidación de Obra` |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **GETEC / SAP (Procesamiento por Lote):** Emisión y ajuste masivo de OCs para grandes volúmenes de Itemplan.
- **Carga Masiva (GETEC):** Interfaz por lotes operada por el equipo de GETEC para sincronización de estados de OC y actas con plataformas contables de SAP.
- **AWS MSK:** Streaming masivo de eventos de liquidación y monitoreo de avance de campaña.

---

## 5. Reglas de Negocio y Mensajes Asociados

* **Consulta obligatoria de glosario:** Las validaciones, restricciones de roles y cálculos financieros de este flujo deben apegarse estrictamente a [`01_glosario/dominios/mas_despliegue.md`](../../../01_glosario/dominios/mas_despliegue.md) y [`01_glosario/terminos-compartidos.md`](../../../01_glosario/terminos-compartidos.md).
* **Prefijos aplicables:** Reglas `RN-MAS-XXX` y Mensajes `MSG-MAS-XXX`.
