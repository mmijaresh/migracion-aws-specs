---
flow_id: FLU-SIT-001
name: Flujo de Proceso: Búsqueda y Saneamiento (B&S)
domain: sites_inventory
application: HubLean
version: 1.0.0
status: APROBADO
participants:
  - Integratel
  - Empresa Colaboradora
  - HubLean
---

# Flujo de Proceso: Búsqueda y Saneamiento (B&S)

> **Identificador del Flujo:** `FLU-SIT-001`  
> **Dominio de Negocio:** `sites_inventory`  
> **Sistema Orquestador:** `HubLean`  
> **Fuente Original:** Archivo Bizagi BPMN / `a46bfec9-dea3-4928-b330-10a64ee64518.diag`

---

## 1. Propósito y Alcance del Proceso
Flujo integral para la adquisición, validación técnica/legal y saneamiento de nuevos sitios de torres e infraestructura móvil/fija, culminando en la generación del Código Único y asignación P.E.S.

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_EmpresaColaboradora ["Actor: Empresa Colaboradora"]
        Gat__c64b9e{"❓ Decisión"}
        Tas_CargaContrat_ea563c["📋 Carga Contratos y Renta"]
        Tas_CargadeLPE_7e1cfd["📋 Carga de LPE"]
        Tas_CargaPlanosA_d01cda["📋 Carga Planos, ATP"]
        Tas_CargaCartade_3d1c6a["📋 Carga Carta de Inicio"]
        Tas_CargadeRepor_6d6c99["📋 Carga de Reporte AC/DC"]
        Tas_CargaLicenci_f250d0["📋 Carga Licencias y D.J"]
        Tas_CargaActadeA_0bb18b["📋 Carga Acta de Aceptación"]
        Tas_RegistroTorr_f9f0f5["📋 Registro Torre, Ubicación, FVT/TSS"]
    end

    subgraph sub_Integratel ["Actor: Integratel"]
        Tas_ValidacindeR_19cee5["📋 Validación de Reporte AC/DC"]
        Tas_ValidarTorre_cf5b24["📋 Validar Torre, Ubicación, FVT/TSS"]
        Int_RegresaraAsi_14293a["📋 Regresar a Asignación"]
        Int_RegresaraAsi_a71d70["📋 Regresar a Asignación"]
        Tas_CreacinReque_57c3dc["📋 Creación Requerimiento de Alta"]
        Tas_Validar_a07c70{"❓ Validar"}
        Tas_Validar_4ed70e{"❓ Validar"}
        Tas_Validar_083df8{"❓ Validar"}
        Tas_AsignarFecha_420b08["📋 Asignar Fecha P.E.S."]
        Tas_ValidarPlano_2b8506["📋 Validar Planos, ATP"]
        Tas_ValidacindeL_038713["📋 Validación de LPE"]
        Int_RegresaraAsi_f4a633["📋 Regresar a Asignación"]
        Tas_Validar_896c00{"❓ Validar"}
        Tas_Validar_f3b276{"❓ Validar"}
        Tas_AsignacindeT_6e0b4f["📋 Asignación de Torrero"]
        End__715ce9(["🔴 Fin"])
        Tas_Validar_1ab9c6{"❓ Validar"}
        Sta__7c5bfb(["🟢 Inicio"])
        Int_RegresaraAsi_0452e0["📋 Regresar a Asignación"]
        Tas_Validar_3042f2{"❓ Validar"}
        Tas_ValidarContr_b3bd48["📋 Validar Contratos y Renta"]
        Tas_ValidacinAct_7490bd["📋 Validación Acta de Aceptación"]
        Int_RegresaraAsi_390bb8["📋 Regresar a Asignación"]
        Gat__baa86e{"❓ Decisión"}
        Int_RegresaraAsi_1cdca7["📋 Regresar a Asignación"]
        Tas_ValidarCarta_4b04b2["📋 Validar Carta de Inicio"]
        Int_RegresaraAsi_0d8285["📋 Regresar a Asignación"]
    end

    subgraph sub_HubLean ["Actor: HubLean"]
        Int_GeneracinCdi_434bab["📋 Generación Código Único"]
    end

    %% Conexiones y Transiciones
    Sta__7c5bfb --> Tas_CreacinReque_57c3dc
    Tas_AsignacindeT_6e0b4f --> Tas_RegistroTorr_f9f0f5
    Tas_Validar_4ed70e -->|Aprobar| Tas_CargaCartade_3d1c6a
    Tas_Validar_4ed70e -->|Devolver| Tas_CargaActadeA_0bb18b
    Tas_ValidacinAct_7490bd --> Tas_Validar_4ed70e
    Tas_ValidarCarta_4b04b2 --> Tas_Validar_3042f2
    Tas_CargaActadeA_0bb18b --> Tas_ValidacinAct_7490bd
    Tas_Validar_083df8 -->|Devolver| Tas_CargadeRepor_6d6c99
    Tas_Validar_1ab9c6 -->|Devolver| Tas_CargadeLPE_7e1cfd
    Tas_Validar_f3b276 -->|Rechazar| Int_RegresaraAsi_0452e0
    Tas_CargaCartade_3d1c6a --> Tas_ValidarCarta_4b04b2
    Gat__baa86e --> Tas_CargaActadeA_0bb18b
    Gat__c64b9e --> Tas_CargadeLPE_7e1cfd
    Tas_Validar_1ab9c6 -->|Aprobar| Gat__baa86e
    Tas_RegistroTorr_f9f0f5 --> Tas_ValidarTorre_cf5b24
    Tas_Validar_a07c70 -->|Aprobar| Int_GeneracinCdi_434bab
    Tas_CargaPlanosA_d01cda --> Tas_ValidarPlano_2b8506
    Tas_Validar_a07c70 -->|Devolver| Tas_RegistroTorr_f9f0f5
    Tas_Validar_896c00 -->|Aprobar| Tas_CargaLicenci_f250d0
    Tas_CargaContrat_ea563c --> Tas_ValidarContr_b3bd48
    Tas_ValidarPlano_2b8506 --> Tas_Validar_896c00
    Tas_Validar_896c00 -->|Devolver| Tas_CargaPlanosA_d01cda
    Tas_Validar_083df8 -->|Aprobar| Gat__baa86e
    Tas_CargaLicenci_f250d0 --> Tas_CargaContrat_ea563c
    Tas_ValidarContr_b3bd48 --> Tas_Validar_f3b276
    Tas_Validar_f3b276 -->|Devolver| Tas_CargaContrat_ea563c
    Gat__c64b9e --> Tas_CargadeRepor_6d6c99
    Tas_CargadeLPE_7e1cfd --> Tas_ValidacindeL_038713
    Tas_CargadeRepor_6d6c99 --> Tas_ValidacindeR_19cee5
    Tas_ValidarTorre_cf5b24 --> Tas_Validar_a07c70
    Tas_ValidacindeR_19cee5 --> Tas_Validar_083df8
    Tas_ValidacindeL_038713 --> Tas_Validar_1ab9c6
    Tas_Validar_f3b276 -->|Aprobar| Gat__c64b9e
    Tas_Validar_3042f2 -->|Devolver| Tas_CargaCartade_3d1c6a
    Tas_CreacinReque_57c3dc --> Tas_AsignacindeT_6e0b4f
    Int_RegresaraAsi_14293a --> Tas_AsignacindeT_6e0b4f
    Int_GeneracinCdi_434bab --> Tas_CargaPlanosA_d01cda
    Tas_Validar_896c00 -->|Rechazar| Int_RegresaraAsi_0d8285
    Tas_Validar_a07c70 -->|Rechazar| Int_RegresaraAsi_f4a633
    Tas_Validar_4ed70e -->|Rechazar| Int_RegresaraAsi_1cdca7
    Tas_Validar_3042f2 -->|Rechazar| Int_RegresaraAsi_a71d70
    Tas_Validar_3042f2 -->|Aprobar| Tas_AsignarFecha_420b08
    Tas_AsignarFecha_420b08 --> End__715ce9
    Tas_Validar_1ab9c6 -->|Rechazar| Int_RegresaraAsi_390bb8
    Tas_Validar_083df8 -->|Rechazar| Int_RegresaraAsi_390bb8
```

---

## 3. Matriz de Transiciones y Secuencia Operativa

| # Paso | Actor / Rol | Acción / Tarea Origen | Condición de Salida / Decisión | Acción / Estado Destino |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Integratel | `Inicio` | Condición: **Secuencial** | Entrega a `Integratel`: `Creación Requerimiento de Alta` |
| 2 | Integratel | `Asignación de Torrero` | Condición: **Secuencial** | Entrega a `Empresa Colaboradora`: `Registro Torre, Ubicación, FVT/TSS` |
| 3 | Integratel | `Validar` | Condición: **Aprobar** | Entrega a `Empresa Colaboradora`: `Carga Carta de Inicio` |
| 4 | Integratel | `Validar` | Condición: **Devolver** | Entrega a `Empresa Colaboradora`: `Carga Acta de Aceptación` |
| 5 | Integratel | `Validación Acta de Aceptación` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar` |
| 6 | Integratel | `Validar Carta de Inicio` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar` |
| 7 | Empresa Colaboradora | `Carga Acta de Aceptación` | Condición: **Secuencial** | Entrega a `Integratel`: `Validación Acta de Aceptación` |
| 8 | Integratel | `Validar` | Condición: **Devolver** | Entrega a `Empresa Colaboradora`: `Carga de Reporte AC/DC` |
| 9 | Integratel | `Validar` | Condición: **Devolver** | Entrega a `Empresa Colaboradora`: `Carga de LPE` |
| 10 | Integratel | `Validar` | Condición: **Rechazar** | Entrega a `Integratel`: `Regresar a Asignación` |
| 11 | Empresa Colaboradora | `Carga Carta de Inicio` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar Carta de Inicio` |
| 12 | Integratel | `Decisión` | Condición: **Secuencial** | Entrega a `Empresa Colaboradora`: `Carga Acta de Aceptación` |
| 13 | Empresa Colaboradora | `Decisión` | Condición: **Secuencial** | Entrega a `Empresa Colaboradora`: `Carga de LPE` |
| 14 | Integratel | `Validar` | Condición: **Aprobar** | Entrega a `Integratel`: `Decisión` |
| 15 | Empresa Colaboradora | `Registro Torre, Ubicación, FVT/TSS` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar Torre, Ubicación, FVT/TSS` |
| 16 | Integratel | `Validar` | Condición: **Aprobar** | Entrega a `HubLean`: `Generación Código Único` |
| 17 | Empresa Colaboradora | `Carga Planos, ATP` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar Planos, ATP` |
| 18 | Integratel | `Validar` | Condición: **Devolver** | Entrega a `Empresa Colaboradora`: `Registro Torre, Ubicación, FVT/TSS` |
| 19 | Integratel | `Validar` | Condición: **Aprobar** | Entrega a `Empresa Colaboradora`: `Carga Licencias y D.J` |
| 20 | Empresa Colaboradora | `Carga Contratos y Renta` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar Contratos y Renta` |
| 21 | Integratel | `Validar Planos, ATP` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar` |
| 22 | Integratel | `Validar` | Condición: **Devolver** | Entrega a `Empresa Colaboradora`: `Carga Planos, ATP` |
| 23 | Integratel | `Validar` | Condición: **Aprobar** | Entrega a `Integratel`: `Decisión` |
| 24 | Empresa Colaboradora | `Carga Licencias y D.J` | Condición: **Secuencial** | Entrega a `Empresa Colaboradora`: `Carga Contratos y Renta` |
| 25 | Integratel | `Validar Contratos y Renta` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar` |
| 26 | Integratel | `Validar` | Condición: **Devolver** | Entrega a `Empresa Colaboradora`: `Carga Contratos y Renta` |
| 27 | Empresa Colaboradora | `Decisión` | Condición: **Secuencial** | Entrega a `Empresa Colaboradora`: `Carga de Reporte AC/DC` |
| 28 | Empresa Colaboradora | `Carga de LPE` | Condición: **Secuencial** | Entrega a `Integratel`: `Validación de LPE` |
| 29 | Empresa Colaboradora | `Carga de Reporte AC/DC` | Condición: **Secuencial** | Entrega a `Integratel`: `Validación de Reporte AC/DC` |
| 30 | Integratel | `Validar Torre, Ubicación, FVT/TSS` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar` |
| 31 | Integratel | `Validación de Reporte AC/DC` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar` |
| 32 | Integratel | `Validación de LPE` | Condición: **Secuencial** | Entrega a `Integratel`: `Validar` |
| 33 | Integratel | `Validar` | Condición: **Aprobar** | Entrega a `Empresa Colaboradora`: `Decisión` |
| 34 | Integratel | `Validar` | Condición: **Devolver** | Entrega a `Empresa Colaboradora`: `Carga Carta de Inicio` |
| 35 | Integratel | `Creación Requerimiento de Alta` | Condición: **Secuencial** | Entrega a `Integratel`: `Asignación de Torrero` |
| 36 | Integratel | `Regresar a Asignación` | Condición: **Secuencial** | Entrega a `Integratel`: `Asignación de Torrero` |
| 37 | HubLean | `Generación Código Único` | Condición: **Secuencial** | Entrega a `Empresa Colaboradora`: `Carga Planos, ATP` |
| 38 | Integratel | `Validar` | Condición: **Rechazar** | Entrega a `Integratel`: `Regresar a Asignación` |
| 39 | Integratel | `Validar` | Condición: **Rechazar** | Entrega a `Integratel`: `Regresar a Asignación` |
| 40 | Integratel | `Validar` | Condición: **Rechazar** | Entrega a `Integratel`: `Regresar a Asignación` |
| 41 | Integratel | `Validar` | Condición: **Rechazar** | Entrega a `Integratel`: `Regresar a Asignación` |
| 42 | Integratel | `Validar` | Condición: **Aprobar** | Entrega a `Integratel`: `Asignar Fecha P.E.S.` |
| 43 | Integratel | `Asignar Fecha P.E.S.` | Condición: **Secuencial** | Entrega a `Integratel`: `Fin` |
| 44 | Integratel | `Validar` | Condición: **Rechazar** | Entrega a `Integratel`: `Regresar a Asignación` |
| 45 | Integratel | `Validar` | Condición: **Rechazar** | Entrega a `Integratel`: `Regresar a Asignación` |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **HubLean Engine:** Generación automática del Código Único de Sitio y validación de coordenadas geográficas.
- **Gestor Documental:** Almacenamiento y custodia de contratos de arrendamiento, licencias municipales, FVT/TSS y reportes AC/DC.
- **AWS MSK:** Tópicos `site.created`, `site.sanitized`, `site.pes_scheduled`.

---

## 5. Reglas de Negocio y Mensajes Asociados

* **Consulta obligatoria de glosario:** Las validaciones, restricciones de roles y cálculos financieros de este flujo deben apegarse estrictamente a [`01_glosario/dominios/sites_inventory.md`](../../../01_glosario/dominios/sites_inventory.md) y [`01_glosario/terminos-compartidos.md`](../../../01_glosario/terminos-compartidos.md).
* **Prefijos aplicables:** Reglas `RN-SIT-XXX` y Mensajes `MSG-SIT-XXX`.
