# Catálogo Funcional de Perfiles, Capacidades y Rutas - Dominio Fija

> **Propósito:** Documentar la matriz de capacidades de negocio (rutas y módulos operativos) y su correspondencia con los microservicios Target en AWS (Spring Boot 3 / Angular) específicamente para el dominio **Fija**.  

---

## 1. Resumen Ejecutivo del Modelo de Seguridad

El modelo RBAC de HubLean para el dominio **Fija** gestiona el acceso mediante tres niveles jerárquicos:
1. **Perfiles de Usuario (`Perfiles`):** Agrupadores de capacidades operativas asignados a usuarios según su rol contractual e institucional en obras de red fija.
2. **Capacidades Funcionales (`Permisos / Funciones`):** Acciones atómicas de negocio (crear obra, cotizar partidas, visar firmas, atender órdenes de compra, registrar quiebres).
3. **Mapeo a Microservicios Target:** Cada capacidad legacy se traduce a un contrato OpenAPI en los microservicios Spring Boot (`ms-fija-core`, `ms-usuarios-iam`, `ms-fastdata`) y a componentes de UI en Angular.

---

## 2. Matriz de Módulos Funcionales y Capacidades

| Módulo Operativo | Módulo Target (Angular / Spring Boot) | Microservicio AWS Target | Principales Capacidades / Rutas |
| :--- | :--- | :--- | :--- |
| **Gestión de Obra (Plan de Obra 2.0)** | `fija-plan-obra` | `ms-fija-core` | Registro de Itemplan (`pqt_regindpo`), Consulta (`consulta`), Detalle de Obra (`detalleObra`), Asignación VR (`liqui`), Pre-Aprobación (`preAprob`). |
| **Cotización y Validación Económica** | `fija-cotizacion` | `ms-fija-core` | Registro Cotización RED (`reCoti`), Validación Cotización (`valCoti`), Bandeja Sisegos (`getBandejaCotizacionIndividual`). |
| **Planta Interna (PIN)** | `fija-planta-interna` | `ms-fija-core` | Registro PIN (`regindPI`), Librería PTR (`plantaInterna`), Detalle PIN (`detallePI`), Bandeja Aprobación PIN (`aprobInterna`). |
| **Gestión de Vale de Reserva (VR)** | `fija-materiales-vr` | `ms-fija-core` | Solicitud VR (`getSolicitudVR`), Bandeja Solicitud VR (`getBandejaSolicitudVr`), Edición VR (`editVRPO`). |
| **Órdenes de Compra (OC)** | `fija-ordenes-compra` | `ms-fija-core` / `ms-fastdata` | Creación OC CAPEX (`createOC`), Creación OC OPEX (`mCreacionOCItemplan`), Atención Masiva OC (`upMasiOcMen`), Quiebres (`getBandejaPresuOCCapex`). |
| **Validación y Liquidación de Obra** | `fija-liquidacion` | `ms-fija-core` | Bandeja Validación (`baVaPoPqt`), Regularización Evidencias (`regularizarEvidenciaItemplan`), Liquidación Retiro (`liquiRetiro`). |
| **Certificación y Firmas Digitales** | `fija-certificacion` | `ms-fija-core` | Bandeja Firma Digital CAPEX (`getBandejaPdtActa`), Firma Digital OPEX (`getBandejaPdtActaOpex`), Descarga Actas (`getDescargaActasOcMasiva`). |
| **Mantenimiento y Catálogos Maestros** | `admin-maestros` | `ms-usuarios-iam` / `ms-fija-core` | Subproyectos (`getMantSubProyecto`), Proyectos (`getMantProyecto`), Partidas PEX (`mantPartidas`), Kit PEX (`getKitPlantaExterna`), Usuarios (`getAdmUsuario`). |
| **Gestión de Averías y O&M** | `fija-averias-om` | `ms-fija-core` | Pre-registro Averías (`getPreRegItemfault`), Validación Averías (`getValidaPreRegItemfault`), Gestor Averías (`getGestionAveria`). |
| **Dashboards y Control de Obra** | `fija-dashboards` | `ms-fastdata` | Situación de Obras (`getDashBoardSituacion`), Obras con Quiebre (`getDashBoardQuiebre`), Control de Tramas (`getControlTramas`), Dashboard Firmas (`getDashFirmasDigitales`). |

---

## 3. Catálogo de Perfiles Clave y Capacidades Asignadas

```mermaid
graph TD
    subgraph Admins ["Administración y Seguridad"]
        P4["ADMINISTRADOR"]
        P101["SOPORTE"]
    end

    subgraph Obras ["Gestión y Supervisión"]
        P92["GESTOR DE OBRA"]
        P94["JEFE DE OBRA TDP"]
        P95["GERENTE DE OBRA"]
    end

    subgraph Contratas ["Empresas Colaboradoras"]
        P5["EECC"]
        P91["JEFE DE OBRA EECC"]
        P37["TECNICO"]
    end

    subgraph Economico ["Económico y Certificación"]
        P97["GESTOR GETEC"]
        P53["GESTOR PRESUPUESTAL"]
        P28["CERTIFICACION"]
        P102["GESTOR DE QUIEBRES"]
    end

    P4 -->|"Acceso Total"| M_ALL["Todos los Módulos"]
    P92 -->|"Alta, Monitoreo, Liquidación"| M_OBRA["Gestión de Obra & Validación"]
    P5 -->|"Cotización, Ejecución, VR"| M_EECC["Cotización & Vale Reserva"]
    P91 -->|"Firma Nivel 1"| M_FIRMAS["Firma Digital Actas"]
    P94 -->|"Firma Nivel 3"| M_FIRMAS
    P95 -->|"Firma Nivel 4 (Cierre)"| M_FIRMAS
    P97 -->|"Atención Masiva OCs"| M_OC["Órdenes de Compra GETEC"]
    P102 -->|"Destrabe Presupuestal"| M_QUIEBRES["Bandejas de Quiebre"]
```

