---
id: HU-FIJ-035
title: "Bandeja y Visor Consolidado de Consulta de Cotización Individual Sisegos y Red Fija"
epic: "HL-133 / Red Fija - Despliegue Fija"
domain: fija
bounded_context: fija
parent_flow: FL-FIJ-RT-CONSULTAITEMFAULTCOTI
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
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Despliegue Fija)  
> **Fecha de Traspaso:** 2026-09-28  
> **Flujo Padre Vinculado:** `FL-FIJ-RT-CONSULTAITEMFAULTCOTI` (`cotizacion-bandeja_consulta_cotizacion_individual.md`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada en el flujo oficial y respaldada por código legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros operacionales o condiciones sujetas a confirmación del analista.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-035`  
- **Título de la Historia:** Bandeja y Visor Consolidado de Consulta de Cotización Individual Sisegos y Red Fija  
- **Sistema Origen (Legacy):** Plan Obra 2.0 (CodeIgniter / AS-IS)  
- **Módulo Funcional:** Cotizaciones y OC / Consulta Cotización Individual  
- **Rol de Usuario (Como):** Gestor Integratel / EECC / Gestor Quiebres  
- **Acción / Necesidad (Quiero):** Gestionar el proceso de consola de filtros multicriterio, visor de detalles y trazabilidad de cotizaciones individuales sisego y red a través de la ruta `/consultaItemfaultCoti`.  
- **Valor / Beneficio (Para):** Garantizar la precisión técnico-económica de la cotización, la trazabilidad de estados en el ciclo de vida del Itemplan y el control presupuestal de Red Fija.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Permite operar la función de `Bandeja y Visor Consolidado de Consulta de Cotización Individual Sisegos y Red Fija` vinculada a la ruta `/consultaItemfaultCoti` con control RBAC por permiso `ID: 185`.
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
| **Botón Procesar/Guardar** | Botón Primario | **Sí** | Ejecuta la acción backend en `cf_cotizacion/C_consulta_cotizacion_individual.php`, validando permisos DB `185`. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Autenticación y Sesión JWT** | Requiere token activo y validez de sesión de usuario. | ✅ Validado. |
| **`RN-GLO-002`** | **Permisos RBAC por Permiso DB** | Acceso restringido al permiso DB `185` en `constants.php`. | ✅ Validado. |
| **`RN-FIJ-001`** | **Estructura Itemplan Fija** | Código de obra debe cumplir formato estándar de 13 dígitos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-001`  
  *Texto oficial:* *"La operación de cotización se ha procesado correctamente para la obra {itemplan}."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-001`  
  *Texto oficial:* *"¿Está seguro de enviar/validar esta cotización? Esta acción actualizará el estado operacional."*

---

## Apéndice Técnico: Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar la lógica transaccional extraída del controlador `cf_cotizacion/C_consulta_cotizacion_individual.php`, vista `vf_cotizacion/v_consulta_cotizacion_individual.php` y modelo `mf_ejecucion/M_cotizaciones.php`.

- **Ruta Backend:** `/consultaItemfaultCoti`  
- **Controlador Legacy:** `cf_cotizacion/C_consulta_cotizacion_individual.php`  
- **Vista Frontend:** `vf_cotizacion/v_consulta_cotizacion_individual.php`  
- **Modelo SQL:** `mf_ejecucion/M_cotizaciones.php`  
- **ID Permiso DB:** `185`  

```gherkin
@STORY-HU-FIJ-035 @DOMAIN-fija
Característica: Bandeja y Visor Consolidado de Consulta de Cotización Individual Sisegos y Red Fija
  Como Gestor Integratel / EECC / Gestor Quiebres
  Quiero acceder a la ruta /consultaItemfaultCoti
  Para ejecutar Consola de Filtros Multicriterio, Visor de Detalles y Trazabilidad de Cotizaciones Individuales Sisego y Red

  @Escenario-01-Exitoso
  Escenario: Operación exitosa en /consultaItemfaultCoti con permiso DB 185
    Dado que el usuario tiene sesión activa con permiso DB 185
    Cuando navega a la ruta "/consultaItemfaultCoti"
    Y completa los campos requeridos para la cotización
    Entonces el sistema procesa la transacción en "cf_cotizacion/C_consulta_cotizacion_individual.php"
    Y retorna respuesta exitosa con mensaje "MSG-SUC-001"
```
