---
id: HU-FIJ-004
title: Motor de Banderas de Automatización Operativa, Imputación Contable y Excepciones de Red
epic: Dominio Fija / Mantenimiento de Maestros
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-013
  - RN-FIJ-014
  - RN-FIJ-015
  - RN-FIJ-026
  - RN-FIJ-029
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Plan Obra 2.0)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Requerimiento y comportamiento funcional especificado por el negocio.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definiciones o acuerdos de integración funcional pendientes por confirmar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-004` ✅ **[Dato Entregado]**
- **Título de la Historia:** Motor de Banderas de Automatización Operativa, Imputación Contable y Excepciones de Red ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** HubLean / Plan de Obras ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> Reportes -> Mantenimiento -> Subproyecto (Fija) -> Modal Tab 1 (Banderas de Automatización) ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Administrador de Red Fija ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Configurar el conjunto de 6 banderas de automatización del subproyecto (aprobación automática de vales de reserva de materiales, adjudicación automática de contratas, modalidad de obras paquetizadas, tipificación contable OPEX vs CAPEX, procesamiento desatendido de órdenes de compra mediante robots RPA y obligatoriedad o excepción de validación técnica en SIROPE) ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Orquestar de forma dinámica el nivel de automatización e intervención humana en el ciclo de vida de las obras, agilizando los tiempos de respuesta y garantizando la correcta imputación contable y validación de red ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Las obras de red fija poseen diferentes niveles de criticidad y volumen. Obras masivas o de emergencia requieren despacho automático de materiales y asignación desatendida de contratistas, mientras que obras mayores exigen visto bueno manual. Las banderas de automatización permiten al gestor definir qué flujos operan de forma 100% desatendida y cuáles requieren supervisión directa.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra en el Tab 1 del modal de configuración de subproyectos (`HU-FIJ-003`).
- **Paso posterior en la operación (✅ Entregado):**  
  Al guardar los cambios, las nuevas obras creadas bajo este subproyecto adoptarán de forma inmediata las reglas de automatización configuradas.
- **Premisa de Estado Operativo (✅ Entregado):**  
  Cada bandera opera de manera independiente y condiciona los pasos operativos del subproceso.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Banderas de Automatización Operativa

| Campo en Pantalla | Tipo de Control UI | Comportamiento y Regla de Negocio Funcional | Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **Aprobación VR Automática** | Interruptor / Checkbox | - **Activo:** El sistema aprueba automáticamente las solicitudes de Vale de Reserva (VR) de materiales sin requerir validación manual en almacén.<br>- **Inactivo:** Exige aprobación manual de un gestor antes de habilitar el retiro de materiales. | ✅ **[Dato Entregado]** |
| **Adjudicación Automática** | Interruptor / Checkbox | - **Activo:** Al crearse la obra, el sistema asigna de forma desatendida la Empresa Colaboradora (EECC) según la matriz zonal de capacidad.<br>- **Inactivo:** Requiere que el gestor seleccione manualmente la contratista. | ✅ **[Dato Entregado]** |
| **¿Paquetizado?** | Interruptor / Checkbox | - **Activo:** Habilita que el subproyecto gestione obras bajo modalidad de órdenes paquetizadas.<br>- **Inactivo:** Opera bajo la modalidad estándar de obra individual unitaria. | ✅ **[Dato Entregado]** |
| **¿OPEX? (Tipo Imputación)** | Interruptor / Checkbox | - **Activo:** Modalidad **OPEX** (Gasto Operativo), exige imputación mediante Combinatoria presupuestal.<br>- **Inactivo:** Modalidad **CAPEX** (Inversión de Capital), exige imputación mediante Código PEP corporativo. | ✅ **[Dato Entregado]** |
| **Robot OC** | Interruptor / Checkbox | - **Activo:** Las solicitudes de creación, edición o certificación de Órdenes de Compra son despachadas y atendidas automáticamente por robots RPA.<br>- **Inactivo:** Se gestionan mediante atención manual en el sistema de abastecimiento. | ✅ **[Dato Entregado]** |
| **Validación SIROPE** | Interruptor / Checkbox | - **Activo:** Exige obligatoriamente la validación conforme de conectividad y potencia óptica en el sistema SIROPE (Estados 3 y 4) previo a liquidar la obra (`RN-FIJ-013`).<br>- **Inactivo:** Otorga excepción técnica (bypass), permitiendo liquidar sin consultar SIROPE (`RN-FIJ-029`). | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Solo usuarios autenticados con rol de administración de red fija pueden modificar banderas operativas. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-013`** | **Validación de Conformidad SIROPE** | Si la validación SIROPE está activa, la obra no puede pasar a terminado sin certificación de Estados 3 y 4. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-014`** | **Despacho Inmediato en Emergencias** | Vinculada con `Aprobación VR Automática = SÍ` para retiro expedito de materiales sin orden previa. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-015`** | **Consistencia Contable OPEX / CAPEX** | Controla si la obra exige estructura PEP o Combinatoria según la bandera configurada. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-026`** | **Orquestación y Gobernanza de Banderas de Automatización** | Disparo coordinado de los 6 flujos de automatización según la combinación de banderas activadas. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-029`** | **Excepción y Gobierno de Validación de Red en SIROPE** | Administra de forma centralizada los subproyectos que están exentos de la validación de enlace óptico. | ✅ **[Dato Entregado]** |

---

## 5. Mensajería del Sistema

- **Mensaje de Alerta (Reconfiguración de Automatización):** `MSG-FIJ-026`  
  *Texto oficial:* `"Banderas de automatización actualizadas. El comportamiento de VR, Robot OC y adjudicación ha sido reconfigurado."`
- **Mensaje Informativo (Excepción de SIROPE Aplicada):** `MSG-FIJ-029`  
  *Texto oficial:* `"Excepción SIROPE actualizada para el subproyecto {subproyecto_id}."`

---

## 6. Referencias Visuales y Auditoría de Brechas

- **Ruta de Evidencias:** `04_borradores/HU-FIJ-004/assets/`
- **Descripción de Pantalla:** Sección interactiva con controles tipo switch dentro del formulario Tab 1 con microtextos de ayuda contextual.
- **Auditoría de Brechas:**
  - ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Definir si la desactivación del Robot OC debe generar una notificación a los administradores de abastecimiento.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @mantenimiento_subproyectos_fija
Característica: Banderas Operativas de Automatización y Reglas de Negocio en Subproyectos Fija

  @smoke @happy_path
  Escenario: Habilitación de la automatización Robot OC en un subproyecto
    Dado que el gestor edita las banderas operativas de un subproyecto Fija
    Cuando activa la opción "Robot OC"
    Y guarda los cambios
    Entonces el sistema permite la generación e inyección desatendida de solicitudes de orden de compra en SAP

  @happy_path
  Escenario: Activación de validación obligatoria contra Site Inventory
    Dado que el gestor activa el switch "Requiere Código Sitio"
    Cuando un usuario intenta crear un Itemplan bajo este subproyecto
    Entonces el sistema exige la presencia y validez del código de sitio para proceder
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 153 (`HU-FIJ-004`)
- **Jira / Requerimiento:** `REQ-FIJ-004 / HU-FIJ-004`
- **Flujo de Negocio Asociado:** `02_contexto/flujos/fija/mantenimiento_subproyectos.md`
