---
id: HU-MAS-006
title: "Especificación Funcional: Gobernanza de Firmas Digitales Móvil"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-006 -- Especificación Funcional: Gobernanza de Firmas Digitales Móvil

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** Modal Configuración → Tab 2 "Firmas del Sub-Proyecto"  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-07  

---

## 1. Declaración de la Historia

**Como** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`)  
**Quiero** Configurar el esquema de firmas digitales del subproyecto: seleccionar jefatura/supervisión TDP, administrar el padrón de jefes de contrata por EECC y habilitar o eximir la firma de la empresa colaboradora  
**Para** Establecer con precisión la cadena de custodia legal en el visado de actas de certificación técnica, diferenciando subproyectos con firma EECC de los tramitados internamente.

---

## 2. Descripción del Requerimiento

### 2.1 Controles del Tab 2: "Firmas del Sub-Proyecto"

| Campo / Sección | Tipo de Control | Obligatorio | Comportamiento |
| :--- | :--- | :---: | :--- |
| **PERMITE FIRMA DE JEFE EECC** | Switch / Checkbox | Sí | Si marcado: exige firma del Jefe EECC como Nivel 1. Si desmarcado: exime la firma EECC e inicia certificación en Supervisor TDP (Necesidad Imperiosa) |
| **GERENTE TDP** | Selector con búsqueda | Sí | Usuarios activos con rol `ROLE_GERENTE_TDP` |
| **JEFE TDP** | Selector con búsqueda | Sí | Usuarios activos con rol `ROLE_JEFE_TDP` |
| **SUPERVISOR TDP** | Selector con búsqueda | Sí | Usuarios activos con rol `ROLE_SUPERVISOR_TDP` |

### 2.2 Matriz: "Firmantes por Empresa Colaboradora (EECC)"

| Columna | Tipo | Obligatorio | Comportamiento |
| :--- | :--- | :---: | :--- |
| **Empresa Colaboradora** | Texto / Badge | Sí | Razón social de la contrata homologada asignada a Más Despliegue |
| **Jefe EECC Asignado** | Selector múltiple | Sí (si firma EECC activa) | Padrón de usuarios con rol Jefe EECC vinculados a la contrata |
| **Estado Firmante** | Badge | Sí | ACTIVO / INACTIVO |

### 2.3 Distinción funcional clave
- **`PERMITE FIRMA DE JEFE EECC` (desmarcado):** La obra no requiere la firma de la contrata en el acta de certificación. El flujo inicia directamente en el Supervisor TDP.
- **`Sin Contrato` (→ HU-MAS-007):** Define si un Itemplan opera sin vinculación contractual con contrata marco. Concepto **independiente** de la firma.

---

## 3. Secuencia Jerárquica de Firmas (`RN-MAS-007`)

```
Si PERMITE FIRMA EECC = Marcado:
  Nivel 1 → Jefe EECC → Nivel 2 → Supervisor TDP → Nivel 3 → Jefe TDP → Nivel 4 → Gerente TDP

Si PERMITE FIRMA EECC = Desmarcado (Necesidad Imperiosa):
  Nivel 1 → Supervisor TDP → Nivel 2 → Jefe TDP → Nivel 3 → Gerente TDP
```

---

## 4. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría de Firmantes | Toda asignación/remoción se registra en log delta |
| `RN-GLO-002` | Control de Acceso | Solo `ROLE_ADMIN_DESPLIEGUE` puede alterar la matriz de firmantes |
| `RN-MAS-007` | Secuencia Jerárquica | Ningún nivel puede firmar sin que el previo haya completado su firma |
| `RN-MAS-015` | Exención de Firma EECC | Si desmarcado, el circuito omite Nivel 1 e inicia en Supervisor TDP |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Admin accede a Tab 2 Firmas"]) --> ToggleEECC{"¿Permite Firma EECC?"}
    ToggleEECC -- "Marcado" --> SelectEECCFirmantes["Selecciona Jefes de Contrata por empresa"]
    ToggleEECC -- "Desmarcado" --> ShowImperiosa["Muestra aviso MSG-MAS-015: Circuito inicia en Supervisor TDP"]
    SelectEECCFirmantes --> SelectTDP
    ShowImperiosa --> SelectTDP["Selecciona Gerente TDP, Jefe TDP y Supervisor TDP"]
    SelectTDP --> ValidateTDP{"¿Gerente, Jefe TDP y Supervisor asignados?"}
    ValidateTDP -- "No" --> ShowTDPError["Bloqueo MSG-MAS-ERR-009: firmantes internos incompletos"]
    ShowTDPError --> SelectTDP
    ValidateTDP -- "Sí" --> NavigateTab3["Navega a Tab 3 (Opciones) o Guarda"]
    NavigateTab3 --> End(["🔴 Configuración de firmas persistida"])
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-MAS-006 @happy_path
Escenario: Exención de firma de contratista por necesidad imperiosa
  Dado que el usuario desmarca "Permite firma de Jefe EECC"
  Y asigna Gerente, Jefe TDP y Supervisor TDP
  Cuando se genera un acta de certificación de este subproyecto
  Entonces el circuito omite el nivel EECC e inicia en Supervisión TDP

@HU-MAS-006 @negative
Escenario: Bloqueo por omisión de firmantes TDP obligatorios
  Dado que el usuario intenta guardar la configuración de firmas
  Cuando omite asignar el Gerente TDP, Jefe TDP o Supervisor TDP
  Entonces el sistema bloquea el guardado con MSG-MAS-ERR-009
```
