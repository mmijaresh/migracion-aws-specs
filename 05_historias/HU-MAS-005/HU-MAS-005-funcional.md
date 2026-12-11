---
id: HU-MAS-005
title: "Especificación Funcional: Motor de Banderas Móvil – Código Sitio, OPEX/CAPEX, SISEGO y OC Bolsa"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-005 -- Especificación Funcional: Motor de Banderas Móvil

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** Modal Configuración → Tab 1 → Sección Banderas Operativas  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-07  

---

## 1. Declaración de la Historia

**Como** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`)  
**Quiero** Activar y configurar 4 opciones de comportamiento operativo del subproyecto móvil mediante interruptores (switches): Código Sitio, Tipo Presupuesto OPEX/CAPEX, SISEGO y OC Bolsa  
**Para** Direccionar correctamente el comportamiento transaccional del registro de obras garantizando validaciones externas, asignación contable y manejo de bolsas presupuestales.

---

## 2. Descripción del Requerimiento

### 2.1 Matriz de Opciones Operativas (Motor de Banderas)

| Opción / Control | Tipo | Defecto | Al Activar (Marcado) | Al Desactivar (Desmarcado) |
| :--- | :--- | :---: | :--- | :--- |
| **CÓDIGO SITIO** | Switch / Checkbox | Desmarcado | Exige validación obligatoria del código de sitio contra Site Inventory en el alta de obra | Sin validación de sitio |
| **TIPO DE PRESUPUESTO** | Switch / Toggle | Desmarcado (CAPEX) | Asigna imputación contable a gasto operativo **OPEX** | Asigna inversión de capital **CAPEX** |
| **SISEGO** | Switch / Checkbox | Desmarcado | Tramita la obra bajo modalidad de cotización interna **SISEGO** | Cotización estándar de contrata |
| **OC BOLSA** | Switch / Checkbox | Desmarcado | Configura el subproyecto como contenedor presupuestal bolsa (Itemplan único que agrupa N ítems hijos) | Modalidad de obra individual estándar |

> **Nota funcional clave:** El término `SISEGO` debe mantenerse tal cual en la interfaz de usuario y en toda la documentación. No renombrar.

---

## 3. Reglas de Negocio

| Código | Nombre | Condición Funcional |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría de Opciones | Todo cambio de opción se registra en el log delta con usuario y timestamp |
| `RN-MAS-012` | Integración HTTP Site Inventory | Si Código Sitio activo → backend consulta Site Inventory obligatoriamente al crear Itemplan |
| `RN-MAS-013` | OC Bolsa Móvil | Si OC Bolsa activo → subproyecto opera como contenedor presupuestal para ítems hijos |

---

## 4. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Admin accede a Tab 1 configuración de banderas"]) --> Toggles["Activa/desactiva los 4 interruptores según necesidad"]
    Toggles --> CodigoSitio{"¿Código Sitio activo?"}
    CodigoSitio -- "Sí" --> SiteValidation["Al registrar obras: valida código sitio contra Site Inventory"]
    CodigoSitio -- "No" --> NoSiteVal["Sin validación de sitio al registrar obras"]
    Toggles --> TipoPres{"¿Tipo Presupuesto activo?"}
    TipoPres -- "Marcado" --> OpexFlow["Imputación contable OPEX"]
    TipoPres -- "Desmarcado" --> CapexFlow["Imputación inversión CAPEX"]
    Toggles --> Sisego{"¿SISEGO activo?"}
    Sisego -- "Sí" --> SisegoFlow["Flujo cotización interna SISEGO"]
    Sisego -- "No" --> StandardFlow["Cotización estándar de contrata"]
    Toggles --> OcBolsa{"¿OC Bolsa activo?"}
    OcBolsa -- "Sí" --> BolsaFlow["Subproyecto = Contenedor bolsa con N hijos"]
    OcBolsa -- "No" --> IndividualFlow["Obra individual estándar"]
    SiteValidation --> Save["Guarda configuración (Tab 2 y 3 completan el modal)"]
    NoSiteVal --> Save
    OpexFlow --> Save
    CapexFlow --> Save
    SisegoFlow --> Save
    StandardFlow --> Save
    BolsaFlow --> Save
    IndividualFlow --> Save
    Save --> End(["🔴 Banderas persistidas y propagadas al flujo de obras"])
```

---

## 5. Criterios de Aceptación BDD

```gherkin
@HU-MAS-005 @happy_path
Escenario: Habilitación de validación obligatoria contra Site Inventory
  Dado que el usuario marca la opción "Código Sitio" en el subproyecto móvil
  Cuando un gestor registra una obra bajo este subproyecto con un código de sitio válido
  Entonces el sistema consulta a Site Inventory vía HTTP y permite el alta

@HU-MAS-005 @negative @integration
Escenario: Bloqueo por código de sitio inexistente
  Dado el subproyecto tiene activa la opción "Código Sitio"
  Cuando se intenta registrar una obra con un código de sitio inexistente
  Entonces el sistema bloquea el registro con MSG-MAS-012

@HU-MAS-005 @bolsa
Escenario: Parametrización de subproyecto bajo modalidad OC Bolsa
  Dado que el usuario activa la opción "OC Bolsa"
  Cuando se crea un Itemplan bajo este subproyecto
  Entonces opera como contenedor financiero que consolida presupuesto para múltiples ítems hijos
```
