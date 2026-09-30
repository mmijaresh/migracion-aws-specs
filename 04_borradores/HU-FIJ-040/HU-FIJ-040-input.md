---
id: HU-FIJ-040
title: "Formulario y Motor de Registro de Cotización de Red Fija con Bucle de Aprobación"
epic: "HL-133 / Red Fija - Despliegue Fija"
domain: fija
bounded_context: fija
parent_flow: FL-FIJ-RT-RECOTI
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
priority: Critical
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Despliegue Fija)  
> **Fecha de Traspaso:** 2026-09-28  
> **Flujo Padre Vinculado:** `FL-FIJ-RT-RECOTI` (`cotizacion-registro_cotizacion_red.md`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada en el flujo oficial y respaldada por código legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros operacionales o condiciones sujetas a confirmación del analista.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-040`  
- **Título de la Historia:** Formulario y Motor de Registro de Cotización de Red Fija con Bucle de Aprobación  
- **Sistema Origen (Legacy):** Plan Obra 2.0 (CodeIgniter / AS-IS)  
- **Módulo Funcional:** Cotizaciones y OC / Registro Cotización RED  
- **Rol de Usuario (Como):** EECC / Gestor de Obra  
- **Acción / Necesidad (Quiero):** Gestionar el proceso de captura de partidas mo/mat, montos preciario, carga de sustentos y generación de solicitud de cotización red fija a través de la ruta `/reCoti`.  
- **Valor / Beneficio (Para):** Garantizar la precisión técnico-económica de la cotización, la trazabilidad de estados en el ciclo de vida del Itemplan y el control presupuestal de Red Fija.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Permite operar la función de `Formulario y Motor de Registro de Cotización de Red Fija con Bucle de Aprobación` vinculada a la ruta `/reCoti` con control RBAC por permiso `ID: 114`.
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
| **Botón Procesar/Guardar** | Botón Primario | **Sí** | Ejecuta la acción backend en `cf_cotizacion/C_registrar_cotizacion.php`, validando permisos DB `114`. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Autenticación y Sesión JWT** | Requiere token activo y validez de sesión de usuario. | ✅ Validado. |
| **`RN-GLO-002`** | **Permisos RBAC por Permiso DB** | Acceso restringido al permiso DB `114` en `constants.php`. | ✅ Validado. |
| **`RN-FIJ-001`** | **Estructura Itemplan Fija** | Código de obra debe cumplir formato estándar de 13 dígitos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-001`  
  *Texto oficial:* *"La operación de cotización se ha procesado correctamente para la obra {itemplan}."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-001`  
  *Texto oficial:* *"¿Está seguro de enviar/validar esta cotización? Esta acción actualizará el estado operacional."*

---

## Apéndice Técnico: Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar la lógica transaccional extraída del controlador `cf_cotizacion/C_registrar_cotizacion.php`, vista `vf_cotizacion/v_registrar_cotizacion.php` y modelo `mf_cotizacion/m_registrar_cotizacion.php`.

- **Ruta Backend:** `/reCoti`  
- **Controlador Legacy:** `cf_cotizacion/C_registrar_cotizacion.php`  
- **Vista Frontend:** `vf_cotizacion/v_registrar_cotizacion.php`  
- **Modelo SQL:** `mf_cotizacion/m_registrar_cotizacion.php`  
- **ID Permiso DB:** `114`  

```gherkin
@STORY-HU-FIJ-040 @DOMAIN-fija
Característica: Formulario y Motor de Registro de Cotización de Red Fija con Bucle de Aprobación
  Como EECC / Gestor de Obra
  Quiero acceder a la ruta /reCoti
  Para ejecutar Captura de Partidas MO/MAT, Montos Preciario, Carga de Sustentos y Generación de Solicitud de Cotización Red Fija

  @Escenario-01-Exitoso
  Escenario: Operación exitosa en /reCoti con permiso DB 114
    Dado que el usuario tiene sesión activa con permiso DB 114
    Cuando navega a la ruta "/reCoti"
    Y completa los campos requeridos para la cotización
    Entonces el sistema procesa la transacción en "cf_cotizacion/C_registrar_cotizacion.php"
    Y retorna respuesta exitosa con mensaje "MSG-SUC-001"
```
