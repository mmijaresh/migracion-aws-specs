---
id: HU-FIJ-041
title: "Dashboard y Reporte de Monitoreo Operativo del Robot RPA de Cotizaciones"
epic: "HL-133 / Red Fija - Despliegue Fija"
domain: fija
bounded_context: fija
parent_flow: FL-FIJ-RT-GETREPORTEROBOT
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Despliegue Fija)  
> **Fecha de Traspaso:** 2026-09-28  
> **Flujo Padre Vinculado:** `FL-FIJ-RT-GETREPORTEROBOT` (`cotizacion-reporte_robot.md`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada en el flujo oficial y respaldada por código legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros operacionales o condiciones sujetas a confirmación del analista.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-041`  
- **Título de la Historia:** Dashboard y Reporte de Monitoreo Operativo del Robot RPA de Cotizaciones  
- **Sistema Origen (Legacy):** Plan Obra 2.0 (CodeIgniter / AS-IS)  
- **Módulo Funcional:** Cotizaciones y OC / Reporte Robot Cotización  
- **Rol de Usuario (Como):** Operador RPA / Administrador / Analista de Red  
- **Acción / Necesidad (Quiero):** Gestionar el proceso de consola de logs de ejecución robot, análisis de quiebres, reintentos y métricas de ingesta rpa a través de la ruta `/getReporteRobot`.  
- **Valor / Beneficio (Para):** Garantizar la precisión técnico-económica de la cotización, la trazabilidad de estados en el ciclo de vida del Itemplan y el control presupuestal de Red Fija.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Permite operar la función de `Dashboard y Reporte de Monitoreo Operativo del Robot RPA de Cotizaciones` vinculada a la ruta `/getReporteRobot` con control RBAC por permiso `ID: 323`.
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
| **Botón Procesar/Guardar** | Botón Primario | **Sí** | Ejecuta la acción backend en `cf_cotizacion/C_reporte_robot.php`, validando permisos DB `323`. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Autenticación y Sesión JWT** | Requiere token activo y validez de sesión de usuario. | ✅ Validado. |
| **`RN-GLO-002`** | **Permisos RBAC por Permiso DB** | Acceso restringido al permiso DB `323` en `constants.php`. | ✅ Validado. |
| **`RN-FIJ-001`** | **Estructura Itemplan Fija** | Código de obra debe cumplir formato estándar de 13 dígitos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-001`  
  *Texto oficial:* *"La operación de cotización se ha procesado correctamente para la obra {itemplan}."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-001`  
  *Texto oficial:* *"¿Está seguro de enviar/validar esta cotización? Esta acción actualizará el estado operacional."*

---

## Apéndice Técnico: Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar la lógica transaccional extraída del controlador `cf_cotizacion/C_reporte_robot.php`, vista `vf_cotizacion/v_reporte_robot.php` y modelo `mf_cotizacion/m_cotizacion_alcance_robot.php`.

- **Ruta Backend:** `/getReporteRobot`  
- **Controlador Legacy:** `cf_cotizacion/C_reporte_robot.php`  
- **Vista Frontend:** `vf_cotizacion/v_reporte_robot.php`  
- **Modelo SQL:** `mf_cotizacion/m_cotizacion_alcance_robot.php`  
- **ID Permiso DB:** `323`  

```gherkin
@STORY-HU-FIJ-041 @DOMAIN-fija
Característica: Dashboard y Reporte de Monitoreo Operativo del Robot RPA de Cotizaciones
  Como Operador RPA / Administrador / Analista de Red
  Quiero acceder a la ruta /getReporteRobot
  Para ejecutar Consola de Logs de Ejecución Robot, Análisis de Quiebres, Reintentos y Métricas de Ingesta RPA

  @Escenario-01-Exitoso
  Escenario: Operación exitosa en /getReporteRobot con permiso DB 323
    Dado que el usuario tiene sesión activa con permiso DB 323
    Cuando navega a la ruta "/getReporteRobot"
    Y completa los campos requeridos para la cotización
    Entonces el sistema procesa la transacción en "cf_cotizacion/C_reporte_robot.php"
    Y retorna respuesta exitosa con mensaje "MSG-SUC-001"
```
