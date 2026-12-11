---
id: HU-FIJ-045
title: "Bandeja Principal y Gobernanza Operativa de Obras Sisegos"
epic: "HL-133 / Red Fija - Despliegue Fija"
domain: fija
bounded_context: fija
parent_flow: FL-FIJ-RT-SISEGOS
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-FIJ-001
  - RN-FIJ-010
  - RN-FIJ-020
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: Critical
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Despliegue Fija)  
> **Fecha de Traspaso:** 2026-09-28  
> **Flujo Padre Vinculado:** `FL-FIJ-RT-SISEGOS` (`sisegos.md`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada en el flujo oficial y respaldada por código legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros operacionales o condiciones sujetas a confirmación del analista.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-045`  
- **Título de la Historia:** Bandeja Principal y Gobernanza Operativa de Obras Sisegos  
- **Sistema Origen (Legacy):** Plan Obra 2.0 (CodeIgniter / AS-IS)  
- **Módulo Funcional:** Cotizaciones y OC / Gestión Obras Sisegos  
- **Rol de Usuario (Como):** Gestor Integratel / Administrador Sisegos  
- **Acción / Necesidad (Quiero):** Gestionar el proceso de bandeja central, asignación de contratistas, derivación a cotización e integración con sistema sisego a través de la ruta `/sisegos`.  
- **Valor / Beneficio (Para):** Garantizar la precisión técnico-económica de la cotización, la trazabilidad de estados en el ciclo de vida del Itemplan y el control presupuestal de Red Fija.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Permite operar la función de `Bandeja Principal y Gobernanza Operativa de Obras Sisegos` vinculada a la ruta `/sisegos` con control RBAC por permiso `ID: 100`.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario accede a la consola previa (Bandeja principal o consulta de obras) y selecciona la opción de cotización correspondiente.
- **Paso posterior en la operación (✅ Entregado):**  
  Al registrar o validar el dictamen, la orden evoluciona de estado en la máquina de estados de Red Fija y notifica al orquestador backend.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Buscador Itemplan** | Input Text | **Sí** | Permite filtrar y localizar la obra / cotización por código único. | ✅ Dato entregado. |
| **Filtro Estado** | Select Dropdown | No | Muestra los estados vigentes del circuito de cotización. | ✅ Dato entregado. |
| **Tabla DataTable** | Grilla de Resultados | **Sí** | Muestra registros ordenados con paginación, sorting y acciones por fila. | ✅ Dato entregado. |
| **Sustento Adjunto** | Uploader Archivos | **Sí** | Carga de evidencias en PDF/ZIP/XLS para respaldar el dictamen de cotización. | ⚠️ Límite máximo estándar: 40 MB. |
| **Botón Procesar/Guardar** | Botón Primario | **Sí** | Ejecuta la acción backend en `cf_fija/C_orquestador.php`, validando permisos DB `100`. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Autenticación y Sesión JWT** | Requiere token activo y validez de sesión de usuario. | ✅ Validado. |
| **`RN-GLO-002`** | **Permisos RBAC por Permiso DB** | Acceso restringido al permiso DB `100` en `constants.php`. | ✅ Validado. |
| **`RN-FIJ-001`** | **Estructura Itemplan Fija** | Código de obra debe cumplir formato estándar de 13 dígitos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-001`  
  *Texto oficial:* *"La operación de cotización se ha procesado correctamente para la obra {itemplan}."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-001`  
  *Texto oficial:* *"¿Está seguro de enviar/validar esta cotización? Esta acción actualizará el estado operacional."*

---

## Apéndice Técnico: Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar la lógica transaccional extraída del controlador `cf_fija/C_orquestador.php`, vista `vf_fija/v_vista.php` y modelo `mf_fija/m_modelo.php`.

- **Ruta Backend:** `/sisegos`  
- **Controlador Legacy:** `cf_fija/C_orquestador.php`  
- **Vista Frontend:** `vf_fija/v_vista.php`  
- **Modelo SQL:** `mf_fija/m_modelo.php`  
- **ID Permiso DB:** `100`  

```gherkin
@STORY-HU-FIJ-045 @DOMAIN-fija
Característica: Bandeja Principal y Gobernanza Operativa de Obras Sisegos
  Como Gestor Integratel / Administrador Sisegos
  Quiero acceder a la ruta /sisegos
  Para ejecutar Bandeja Central, Asignación de Contratistas, Derivación a Cotización e Integración con Sistema Sisego

  @Escenario-01-Exitoso
  Escenario: Operación exitosa en /sisegos con permiso DB 100
    Dado que el usuario tiene sesión activa con permiso DB 100
    Cuando navega a la ruta "/sisegos"
    Y completa los campos requeridos para la cotización
    Entonces el sistema procesa la transacción en "cf_fija/C_orquestador.php"
    Y retorna respuesta exitosa con mensaje "MSG-SUC-001"
```
