---
id: HU-MAS-005
title: "Motor de Banderas Móvil: Integración HTTP con Site Inventory, Opex/Capex, Sisego y Agrupación OC Bolsa"
epic: Más Despliegue (Plan Obra 2.1)
domain: mas_despliegue
bounded_context: mantenimiento_subproyectos_movil
shared_dependencies:
  - sites_inventory
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-MAS-002
  - HU-MAS-004
applicable_business_rules:
  - RN-GLO-001
  - RN-MAS-012
  - RN-MAS-013
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `mas_despliegue` (Más Despliegue / Subproyectos Móvil)  
> **Fecha de Traspaso:** 2026-09-15  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su requerimiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, catálogos pendientes o definiciones abiertas.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-005` ✅ [Dato Entregado]
- **Título de la Historia:** Motor de Banderas Móvil: Integración HTTP con Site Inventory, Opex/Capex, Sisego y Agrupación OC Bolsa ✅ [Dato Entregado]
- **Sistema Origen (Legacy):** HubLean Legacy - Módulo Mantenimiento Subproyecto / Modal Edición ✅ [Dato Entregado]
- **Módulo Funcional:** Mantenimiento de Subproyectos / Modal Configuración / Tab 1 Banderas Operativas ✅ [Dato Entregado]
- **Rol de Usuario (Como):** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE` / `idRol = 1`) ✅ [Dato Entregado]
- **Acción / Necesidad (Quiero):** Activar y configurar las opciones de comportamiento operativo y contable del subproyecto: Exigencia de Código Sitio (Site Inventory), Tipo de Presupuesto (OPEX/CAPEX), Modalidad SISEGO y Agrupación de OC Bolsa. ✅ [Dato Entregado]
- **Valor / Beneficio (Para):** Direccionar correctamente el comportamiento transaccional del registro de obras, garantizando validaciones externas de sitios celulares, asignación contable adecuada y manejo de bolsas presupuestales. ✅ [Dato Entregado]

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Las obras de telefonía móvil varían ampliamente en su naturaleza: algunas requieren verificación de emplazamiento físico en torres celulares (*Site Inventory*), otras manejan cotizaciones directas internas (*SISEGO*), imputan a gasto operativo (*OPEX*) o capitalizable (*CAPEX*), o consolidan financiamiento conjunto en un macro-contenedor presupuestal (*OC Bolsa*).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario completa los campos técnicos iniciales en el Tab 1 (`HU-MAS-004`) y procede a configurar los controles del motor de opciones en el mismo Tab 1.
- **Paso posterior en la operación (✅ Entregado):**  
  Al activarse estas opciones, los módulos aguas abajo (como Registro de Obra `HU-MAS-001` y Liquidación de POs) heredan dinámicamente las compuertas lógicas correspondientes.
- **Premisa de Estado Operativo (✅ Entregado):**  
  - `CÓDIGO SITIO`: Si está marcado / activo, todo Itemplan creado bajo este subproyecto debe validar la existencia y estado activo del código de sitio contra el sistema *Site Inventory* vía HTTP desacoplado (`RN-MAS-012`).
  - `TIPO DE PRESUPUESTO`: Si está marcado opera como `OPEX`; si está desmarcado opera como `CAPEX`.
  - `SISEGO`: Si está marcado / activo, habilita el flujo de cotización interna SISEGO (manteniendo estrictamente el término funcional `SISEGO`).
  - `OC BOLSA`: Si está marcado / activo, define al subproyecto como contenedor presupuestal bolsa (un Itemplan único que agrupa múltiples ítems hijos, diferenciándose del flujo de Obra Pública Madre/Hijo por sus reglas presupuestales de bolsa) (`RN-MAS-013`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Matriz de Opciones Operativas (Tab 1 - Configuración)
| Opción / Control | Tipo de Control | Valor por Defecto | Comportamiento al Activar (Marcado) | Comportamiento al Desactivar (Desmarcado) | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **CÓDIGO SITIO** | Checkbox / Switch | Desmarcado | Exige validación obligatoria del código de sitio contra *Site Inventory* vía servicio HTTP en el alta de obra. | No exige validación de sitio contra Site Inventory en el alta. | ✅ [Dato Entregado] |
| **TIPO DE PRESUPUESTO** | Checkbox / Toggle | Desmarcado (CAPEX) | Asigna la imputación contable a gasto operativo **`OPEX`**. | Asigna la imputación contable a inversión de capital **`CAPEX`**. | ✅ [Dato Entregado] |
| **SISEGO** | Checkbox / Switch | Desmarcado | Tramita la obra bajo modalidad de cotización y requerimiento interno **`SISEGO`**. | Tramita la obra bajo modalidad de cotización estándar de contrata. | ✅ [Dato Entregado] |
| **OC BOLSA** | Checkbox / Switch | Desmarcado | Configura el subproyecto bajo modalidad **OC Bolsa** (Itemplan único contenedor que agrupa $N$ ítems hijos). | Opera bajo modalidad de obra individual estándar sin agrupación de bolsa. | ✅ [Dato Entregado] |

> 🚫 **Fuera de Alcance para esta HU:** La arquitectura del servicio externo de Site Inventory (es un sistema periférico integrado por REST/HTTP). La configuración de firmas digitales se especifica en `HU-MAS-006`.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría de Opciones** | Todo cambio de opciones se registra en el log delta con usuario y timestamp. | ✅ [Validado] |
| **`RN-MAS-012`** | **Integración HTTP Site Inventory** | Si `Código Sitio` está marcado, el backend consulta a Site Inventory mediante cliente REST desacoplado. | ✅ [Validado] |
| **`RN-MAS-013`** | **Reglas de OC Bolsa Móvil** | Si `OC Bolsa` está marcada, el subproyecto habilita agrupación presupuestal bolsa para múltiples ítems hijos. | ✅ [Validado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Error e Integración:**
  - `MSG-MAS-012`: *"El código de sitio ingresado no existe en Site Inventory o no responde el servicio HTTP de validación."*
  - `MSG-MAS-ERR-008`: *"Error al comunicar con el servicio de Site Inventory. Verifique la conectividad de red o intente nuevamente."*
- **Mensajes Informativos:**
  - `MSG-MAS-013`: *"El subproyecto opera bajo modalidad OC Bolsa; los ítems hijos consumirán el presupuesto del Itemplan bolsa."*
  - `MSG-MAS-INF-002`: *"Modalidad contable establecida en OPEX (Gasto Operativo)."*
  - `MSG-MAS-INF-003`: *"Modalidad contable establecida en CAPEX (Inversión de Capital)."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Checkboxes de Opciones Operativas en Modal As-Is
* **Archivo local:** [`assets/modal_subproyecto_tab1_banderas.png`](assets/modal_subproyecto_tab1_banderas.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Sección del modal de edición que muestra los 4 checkboxes: "Código Sitio", "Tipo de Presupuesto (OPEX/CAPEX)", "SISEGO" y "OC Bolsa", con sus tooltips informativos.
* **Comportamiento esperado en el nuevo sistema:** Switches reactivos Angular con etiquetas accesibles e indicadores de estado inmediatos.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @mantenimiento_subproyectos_movil
Característica: Motor de Banderas Móvil: Código Sitio, Presupuesto y Agrupación Bolsa

  @happy_path
  Escenario: Habilitación de validación obligatoria contra Site Inventory
    Dado que el usuario marca la opción "Código Sitio" en el subproyecto móvil
    Cuando un gestor registra una nueva obra bajo este subproyecto
    Entonces el sistema consulta obligatoriamente a Site Inventory vía HTTP
    Y exige que el código de sitio exista y se encuentre activo para permitir el alta

  @happy_path
  Escenario: Parametrización de subproyecto bajo modalidad OC Bolsa
    Dado que el usuario activa la opción "OC Bolsa" en la configuración
    Cuando se crea un Itemplan bajo este subproyecto
    Entonces opera como contenedor financiero que consolida presupuesto para múltiples ítems hijos
```

---

## 8. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** `https://hublean.telefonica.com.pe/mantenimiento/subproyecto#banderas`
- **Jira / Ticket Origen:** `MAS-REQ-005`
- **Módulo Origen:** Módulo de Mantenimiento Subproyectos (Más Despliegue)
- **Contrato REST Periférico:** `GET /api/v1/site-inventory/sites/{codigoSitio}`
